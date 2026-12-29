import Std

/- A gate is in its controlling state when some port fires. A marked
   input is a gate with one port. Supports end at other marks. -/
namespace Thin

variable {P V : Type}
abbrev Word (V : Type) := V → Bool
abbrev Ports (V P : Type) := Nat → P → Word V → Prop
abbrev Support (V P : Type) := Nat → P → V → Prop

def onGate (f : Ports V P) (i : Nat) (x : Word V) : Prop := ∃ j, f i j x

def localRule (f : Ports V P) (u : Support V P) : Prop :=
  ∀ i j x y, (∀ v, u i j v → x v = y v) →
    (∀ k, k < i → (onGate f k x ↔ onGate f k y)) → (f i j x ↔ f i j y)

def witness (f : Ports V P) (x : Word V) (c : Nat → Option P) : Prop :=
  ∀ i, (c i = none → ¬onGate f i x) ∧ (∀ j, c i = some j → f i j x)

noncomputable def keep (touch : Nat → P → Prop) (i : Nat) (z : Option P) :
    Option P := by
  classical
  exact z.bind fun j => if touch i j then some j else none

/- A controlling port in the first assignment either survives, so is
   also present in the second, or only sees pins common to both. -/
theorem controller {f : Ports V P} {x y : Word V} {c e : Nat → Option P}
    {touch : Nat → P → Prop} {i : Nat}
    (a : witness f x c) (b : witness f y e)
    (r : keep touch i (c i) = keep touch i (e i))
    (same : ∀ j, ¬touch i j → (f i j x ↔ f i j y))
    (hx : onGate f i x) : ∃ j, f i j x ∧ f i j y := by
  cases hc : c i with
  | none => exact False.elim ((a i).1 hc hx)
  | some j =>
    have hj := (a i).2 j hc
    refine ⟨j, hj, ?_⟩
    by_cases h : touch i j
    · cases he : e i with
      | none => simp [keep, hc, he, h] at r
      | some l =>
        by_cases hl : touch i l
        · have eq : j = l := by simpa [keep, hc, he, h, hl] using r
          exact (b i).2 j (eq ▸ he)
        · simp [keep, hc, he, h, hl] at r
    · exact (same j h).mp hj

noncomputable def splice (inside : V → Prop) (x y : Word V) : Word V := by
  classical
  exact fun v => if inside v then x v else y v

/- One compressed record suffices for all row surgeries satisfying
   the stated separation. All other active groups can vary at once. -/
theorem preserve {f : Ports V P} {x y : Word V} {c e : Nat → Option P}
    {touch : Nat → P → Prop} {u : Support V P} {inside : V → Prop}
    (l : localRule f u) (a : witness f x c) (b : witness f y e)
    (r : ∀ i, keep touch i (c i) = keep touch i (e i))
    (quiet : ∀ i j, ¬touch i j → ∀ v, u i j v → x v = y v)
    (cut : ∀ i j v w, u i j v → u i j w → inside v → ¬inside w → x w = y w)
    (i : Nat) :
    (onGate f i x ↔ onGate f i y) ∧ (onGate f i (splice inside x y) ↔ onGate f i x) := by
  induction i using Nat.strongRecOn with
  | ind i ih =>
    have same (j) (h : ¬touch i j) := l i j x y (quiet i j h) fun k hk => (ih k hk).1
    have cx := controller a b (r i) same
    have cy := controller b a (r i).symm fun j h => (same j h).symm
    have eq : onGate f i x ↔ onGate f i y := by
      constructor
      · intro h
        obtain ⟨j, _, hj⟩ := cx h
        exact ⟨j, hj⟩
      · intro h
        obtain ⟨j, _, hj⟩ := cy h
        exact ⟨j, hj⟩
    have side (j) : (f i j (splice inside x y) ↔ f i j x) ∨
                     (f i j (splice inside x y) ↔ f i j y) := by
      by_cases hv : ∃ v, u i j v ∧ inside v
      · obtain ⟨v, uv, vin⟩ := hv
        left
        apply l i j _ _ _ fun k hk => (ih k hk).2
        intro w uw
        by_cases win : inside w
        · simp [splice, win]
        · simp [splice, win, cut i j v w uv uw vin win]
      · right
        apply l i j _ _ _ fun k hk => (ih k hk).2.trans (ih k hk).1
        intro w uw
        have hw : ¬inside w := fun hi => hv ⟨w, uw, hi⟩
        simp [splice, hw]
    refine ⟨eq, ?_, ?_⟩
    · rintro ⟨j, hj⟩
      exact (side j).elim (fun h => ⟨j, h.mp hj⟩) (fun h => eq.mpr ⟨j, h.mp hj⟩)
    · intro h
      obtain ⟨j, hx, hy⟩ := cx h
      exact ⟨j, (side j).elim (fun he => he.mpr hx) (fun he => he.mpr hy)⟩

#print axioms controller
#print axioms preserve
end Thin
