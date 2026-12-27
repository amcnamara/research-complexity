/-! One graph on all first messages and supplier labelings.
    A collision is safe precisely when every shared question sees
    two equal labels somewhere in its full supplier support. -/

namespace Growing

variable {X Y Z L U V : Type}

def Chain (A : X → U) (P : X → Z → Prop) (Q : Y → Z → Prop)
    (f : Y → Z → Bool) (V : Type) : Prop :=
  ∃ (B : U → Y → V) (D : V → Z → Bool),
    ∀ x y z, P x z → Q y z → D (B (A x) y) z = f y z

def Safe (P : X → Z → Prop) (A : X → U) (B : U → (X → L) → V) : Prop :=
  ∀ (x x' : X) (h g : X → L) (z : Z), P x z → P x' z →
    B (A x) h = B (A x') g → ∃ u v, P u z ∧ P v z ∧ h u = g v

def Allowed (P : X → Z → Prop) (h : X → L) (w : Z × (L → Bool)) : Prop :=
  ∀ u v, P u w.1 → P v w.1 → w.2 (h u) = w.2 (h v)

noncomputable def Answer (P : X → Z → Prop) (h : X → L) (w : Z × (L → Bool)) : Bool :=
  by
    classical
    exact decide (∃ u, P u w.1 ∧ w.2 (h u) = true)

def Dup (P : X → Z → Prop) (L : Type) (u : X) (w : Z × (L → Bool)) : Prop := P u w.1

variable {P : X → Z → Prop} {A : X → U}

theorem agreement (x : X) (h : X → L) (w : Z × (L → Bool))
    (hp : Dup P L x w) (hq : Allowed P h w) :
    Answer P h w = w.2 (h x) := by
  classical
  unfold Answer
  cases hx : w.2 (h x)
  · apply decide_eq_false
    rintro ⟨u, hu, he⟩
    exact Bool.false_ne_true (hx.symm.trans ((hq x u hp hu).trans he))
  · exact decide_eq_true ⟨x, hp, hx⟩

theorem necessary
    (hc : Chain A (Dup P L) (Allowed P) (Answer P) V) :
    ∃ B : U → (X → L) → V, Safe P A B := by
  classical
  obtain ⟨B, D, ok⟩ := hc
  refine ⟨B, ?_⟩
  intro x x' h g z hx hx' same
  apply Classical.byContradiction
  intro bad
  let t := fun l : L => decide (∃ u, P u z ∧ h u = l)
  have yes : ∀ u, P u z → t (h u) = true :=
    fun u hu => decide_eq_true ⟨u, hu, rfl⟩
  have no : ∀ v, P v z → t (g v) = false := by
    intro v hv
    apply decide_eq_false
    rintro ⟨u, hu, he⟩
    exact bad ⟨u, v, hu, hv, he⟩
  have ht : Allowed P h (z,t) := fun u v hu hv => (yes u hu).trans (yes v hv).symm
  have gt : Allowed P g (z,t) := fun u v hu hv => (no u hu).trans (no v hv).symm
  have left := (ok x h (z,t) hx ht).trans ((agreement x h (z,t) hx ht).trans (yes x hx))
  have right := (ok x' g (z,t) hx' gt).trans ((agreement x' g (z,t) hx' gt).trans (no x' hx'))
  rw [same, right] at left
  exact Bool.false_ne_true left

theorem sufficient {Q : Y → Z → Prop} {f : Y → Z → Bool}
    (β : X → Y → L) (read : L → Z → Bool)
    (ok : ∀ x y z, P x z → Q y z → f y z = read (β x y) z)
    (hc : ∃ B : U → (X → L) → V, Safe P A B) :
    Chain A P Q f V := by
  classical
  obtain ⟨B, safe⟩ := hc
  let report := fun (a : U) y => B a (fun x => β x y)
  let yes := fun m z => ∃ u v, P u z ∧ Q v z ∧ report (A u) v = m ∧ f v z = true
  refine ⟨report, fun m z => decide (yes m z), ?_⟩
  intro x y z hp hq
  cases e : f y z
  · apply decide_eq_false
    rintro ⟨u, v, hu, hv, eq, ht⟩
    obtain ⟨r, s, hr, hs, he⟩ := safe u x (fun a => β a v) (fun a => β a y) z hu hp eq
    have hval := (ok r v z hr hv).trans ((congrArg (fun l => read l z) he).trans
      (ok s y z hs hq).symm)
    exact Bool.false_ne_true (e.symm.trans (hval.symm.trans ht))
  · exact decide_eq_true ⟨x, y, hp, hq, rfl, e⟩

theorem universal :
    Chain A (Dup P L) (Allowed P) (Answer P) V ↔
      ∃ B : U → (X → L) → V, Safe P A B := by
  constructor
  · exact necessary
  · intro hc
    obtain ⟨B, safe⟩ := hc
    apply sufficient (fun x (h : X → L) => h x)
      (fun l (w : Z × (L → Bool)) => w.2 l) agreement
    exact ⟨B, fun x x' h g w hp hp' e => safe x x' h g w.1 hp hp' e⟩

#print axioms sufficient
#print axioms universal

end Growing
