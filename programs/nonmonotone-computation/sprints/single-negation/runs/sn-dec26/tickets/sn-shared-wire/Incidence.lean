import Pivots

/-! The all-pivot incidence criterion (19). The claim here is semantic.
    A direction vector can have arbitrarily large positive cost. -/
namespace Pivots

variable {I : Type}
def inter (x y : Word I) : Word I := fun i => x i ∧ y i
def join (x y : Word I) : Word I := fun i => x i ∨ y i

def inside (a d : Bit I) (z : Word I → Word I) : Prop :=
  ∀ x, pivot a d x →
    pivot a d (inter x (z x)) ∧ pivot a d (join x (z x))

def choices (w : Bit I) : Prop :=
  ∃ lower upper : {x // w x} → Word I,
    (∀ x, low w (lower x) ∧ sub (lower x) x.val) ∧
    (∀ x, high w (upper x) ∧ sub x.val (upper x)) ∧
    ∀ x y, sub x.val y.val → sub (lower y) (upper x)

theorem necessity (l : List I) (all : ∀ i, i ∈ l) (a d : Bit I)
    (z : Word I → Word I) (rev : ∀ x y, sub x y → sub (z y) (z x))
    (keep : inside a d z) : choices (pivot a d) := by
  classical
  let W := {x // pivot a d x}
  have bot (x : W) := (endpoints l all _ _ (keep x.val x.property).1).1
  have top (x : W) := (endpoints l all _ _ (keep x.val x.property).2).2
  refine ⟨fun x => (bot x).choose, fun x => (top x).choose, ?_, ?_, ?_⟩
  · intro x
    exact ⟨(bot x).choose_spec.1, fun i h => ((bot x).choose_spec.2 i h).1⟩
  · intro x
    exact ⟨(top x).choose_spec.1, fun i h => (top x).choose_spec.2 i (Or.inl h)⟩
  · intro x y xy i h
    exact (top x).choose_spec.2 i (Or.inr (rev _ _ xy i ((bot y).choose_spec.2 i h).2))

theorem noClamp (a d : Bit I) (ma : mono a) (md : mono d)
    (z : Word I → Word I) (keep : inside a d z)
    (x : Word I) (wx : pivot a d x) :
    image a d (fun i y => ¬z y i) x = z x := by
  funext i
  apply propext
  change (¬(a (add x i) ∨ ((¬z x i) ∧ d (erase x i)))) ↔ z x i
  constructor
  · intro ok
    apply Classical.byContradiction
    intro no
    have h : sub (inter x (z x)) (erase x i) :=
      fun _ t => ⟨t.1, fun e => no (e ▸ t.2)⟩
    exact ok (.inr ⟨no, md h (keep x wx).1.2⟩)
  · intro yes bad
    rcases bad with stop | stop
    · have h : sub (add x i) (join x (z x)) :=
        fun _ t => t.elim Or.inl (fun e => Or.inr (e.symm ▸ yes))
      exact (keep x wx).2.1 (ma h stop)
    · exact stop.1 yes

theorem incidence (l : List I) (all : ∀ i, i ∈ l) (a d : Bit I)
    (ma : mono a) (md : mono d) :
    (∃ t : I → Bit I, (∀ i, mono (t i)) ∧ inside a d (image a d t)) ↔
      choices (pivot a d) := by
  constructor
  · rintro ⟨t, mt, keep⟩
    exact necessity l all a d _ (fun _ _ h => reverse a d t ma md mt h) keep
  · rintro ⟨lower, upper, below, above, cross⟩
    let z : Word I → Word I :=
      fun x i => ∃ y, sub x y.val ∧ lower y i
    have keep : inside a d z := by
      intro x wx
      let v : {x // pivot a d x} := ⟨x, wx⟩
      have bot : sub (lower v) (inter x (z x)) :=
        fun i h => ⟨(below v).2 i h, v, refl x, h⟩
      have top : sub (join x (z x)) (upper v) := by
        intro i h
        rcases h with xi | ⟨y, xy, yi⟩
        · exact (above v).2 i xi
        · exact cross v y xy i yi
      exact ⟨⟨fun h => wx.1 (ma (fun _ t => t.1) h), md bot (below v).1.1.2⟩,
        ⟨fun h => (above v).1.1.1 (ma top h), md (fun _ t => Or.inl t) wx.2⟩⟩
    refine ⟨fun i x => ¬z x i, ?_, ?_⟩
    · intro i x y xy no yes
      obtain ⟨v, yv, vi⟩ := yes
      exact no ⟨v, trans xy yv, vi⟩
    · intro x wx
      rw [noClamp a d ma md z keep x wx]
      exact keep x wx

#print axioms necessity
#print axioms noClamp
#print axioms incidence

end Pivots
