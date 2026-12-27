import Mathlib.Data.Fintype.Card
import Mathlib.Tactic.Choose

namespace QuarterAncestry

variable {A I : Type}

-- The label fixes a slot even on a failed child. Each slot has a
-- fixed reverse walk (extend it arbitrarily where undefined).
theorem slot {child : A → I → A → Prop}
    {index : A → I} {back : I → A → A}
    (localRule : ∀ x i z, child x i z → index z = i ∧ back i z = x)
    {x y z : A} {i j : I} (hx : child x i z) (hy : child y j z) :
    x = y ∧ i = j := by
  obtain ⟨rfl, rfl⟩ := localRule x i z hx
  obtain ⟨rfl, rfl⟩ := localRule y j z hy
  exact ⟨rfl, rfl⟩

inductive Path (E : A → A → Prop) (u : A) : ℕ → A → Prop
  | base : Path E u 0 u
  | step {n : ℕ} {x y : A} : Path E u n x → E x y → Path E u (n+1) y

variable {E : A → A → Prop}

def Root (E : A → A → Prop) (r : A) := ∀ z, ¬ E z r

theorem unique (inward : ∀ x y z, E x z → E y z → x = y)
    {r s : A} (hr : Root E r) (hs : Root E s) {n m : ℕ} {z : A}
    (p : Path E r n z) (q : Path E s m z) : r = s ∧ n = m := by
  induction p generalizing m with
  | base =>
    cases q with
    | base => exact ⟨rfl, rfl⟩
    | step _ e => exact False.elim (hr _ e)
  | step p edge ih =>
    cases q with
    | base => exact False.elim (hs _ edge)
    | step prev alt =>
      obtain rfl := inward _ _ _ edge alt
      obtain ⟨rs, len⟩ := ih prev
      exact ⟨rs, congrArg Nat.succ len⟩

-- Two different good roots cannot be charged for the same failure.
theorem clean (inward : ∀ x y z, E x z → E y z → x = y)
    {R D : Type} [Fintype R] [Fintype D]
    (start : R → A) (failed : D → A) (inj : Function.Injective start)
    (root : ∀ r, Root E (start r)) (surplus : Fintype.card D < Fintype.card R) :
    ∃ r : R, ∀ d : D, ∀ n, ¬ Path E (start r) n (failed d) := by
  by_contra! bad
  choose f n hf using bad
  have mono : Function.Injective f := by
    intro i j eq
    have p := hf i
    rw [eq] at p
    exact inj (unique inward (root i) (root j) p (hf j)).1
  exact (Nat.not_le_of_lt surplus) (Fintype.card_le_of_injective _ mono)

theorem initialPath {r z : A} {n : ℕ} (p : Path E r n z) :
    ∀ i ≤ n, ∃ y, Path E r i y := by
  induction p with
  | base =>
    intro i hi
    obtain rfl := Nat.eq_zero_of_le_zero hi
    exact ⟨r, .base⟩
  | @step n x y prev edge ih =>
    intro i hi
    rcases Nat.eq_or_lt_of_le hi with eq | lt
    · subst i
      exact ⟨y, .step prev edge⟩
    · exact ih i (Nat.le_of_lt_succ lt)

theorem finiteDepth [Fintype A] (inward : ∀ x y z, E x z → E y z → x = y)
    {r z : A} (hr : Root E r) {n : ℕ} (p : Path E r n z) :
    n < Fintype.card A := by
  have seen : ∀ i : Fin (n+1), ∃ y, Path E r i.val y :=
    fun i => initialPath p i.val (Nat.le_of_lt_succ i.isLt)
  choose f hf using seen
  have mono : Function.Injective f := by
    intro i j eq
    have q := hf i
    rw [eq] at q
    exact Fin.ext (unique inward hr hr q (hf j)).2
  have card := Fintype.card_le_of_injective _ mono
  rw [Fintype.card_fin] at card
  exact card

#print axioms slot
#print axioms unique
#print axioms clean
#print axioms finiteDepth
end QuarterAncestry
