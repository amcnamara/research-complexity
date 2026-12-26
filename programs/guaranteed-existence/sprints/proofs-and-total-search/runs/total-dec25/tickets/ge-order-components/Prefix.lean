import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Fintype.Card
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace OrderingPrefix

open Finset
open scoped Classical

variable {V Ω : Type*} [Fintype V] [Fintype Ω]

/-- Uniform samples of the prefix, conditional on any fixed full outsider order.
G is the set of required edges between outsiders. R records compatibility with
the triangle. We impose no conditions on new edges inside the prefix. -/
theorem insertion (G old : V → V → Prop) (sel : Ω → V → Prop)
    (new : Ω → V → V → Prop) (R : Ω → Prop)
    (forward : ∀ w x y, sel w x → ¬ sel w y → new w x y)
    (backward : ∀ w x y, ¬ sel w x → sel w y → ¬ new w x y)
    (tail : ∀ w x y, ¬ sel w x → ¬ sel w y → (new w x y ↔ old x y))
    (f b : ℕ)
    (one : ∀ x, #{w | sel w x} ≤ f)
    (two : ∀ x y, G x y → #{w | sel w x ∧ sel w y} ≤ b) :
    let actual : Finset Ω := {w | R w ∧ ∀ x y, G x y → new w x y}
    let proxy : Finset Ω := {w | R w ∧ ∀ x y, G x y → old x y ∧ ¬ sel w y}
    proxy.card ≤ actual.card ∧ actual.card ≤ proxy.card + 2*f + Fintype.card V*b := by
  intro actual proxy
  constructor
  · apply card_le_card
    intro w hw
    obtain ⟨hr, h⟩ := (mem_filter.mp hw).2
    refine mem_filter.mpr ⟨mem_univ _, hr, ?_⟩
    intro x y g
    obtain ⟨ho, hy⟩ := h x y g
    by_cases hx : sel w x
    · exact forward w x y hx hy
    · exact (tail w x y hx hy).mpr ho
  by_cases ok : ∀ x y, G x y → old x y
  · -- If a selected vertex has a required predecessor, ALL of them are selected.
    let bad (y : V) : Finset Ω :=
      {w | sel w y ∧ (∃ x, G x y) ∧ ∀ x, G x y → sel w x}
    have each (y : V) (_ : y ∈ univ) : (bad y).card ≤ b := by
      by_cases has : ∃ x, G x y
      · obtain ⟨x, g⟩ := has
        apply le_trans _ (two x y g)
        apply card_le_card
        intro w hw
        obtain ⟨hy, _, h⟩ := (mem_filter.mp hw).2
        exact mem_filter.mpr ⟨mem_univ _, h x g, hy⟩
      · simp [bad, has]
    have contain : actual ⊆ proxy ∪ univ.biUnion bad := by
      intro w hw
      obtain ⟨hr, h⟩ := (mem_filter.mp hw).2
      apply mem_union.mpr
      by_cases good : ∀ x y, G x y → ¬ sel w y
      · exact Or.inl (mem_filter.mpr ⟨mem_univ _, hr, fun x y g => ⟨ok x y g, good x y g⟩⟩)
      push_neg at good
      obtain ⟨x, y, g, hy⟩ := good
      right
      refine mem_biUnion.mpr ⟨y, mem_univ y, mem_filter.mpr ⟨mem_univ _, hy, ⟨x, g⟩, ?_⟩⟩
      intro z hz
      by_contra hno
      exact backward w z y hno hy (h z y hz)
    apply (card_le_card contain).trans
    apply (card_union_le _ _).trans
    exact Nat.add_le_add (Nat.le_add_right _ _) (card_biUnion_le_card_mul univ bad b each)
  · -- One fixed failed edge must meet the selected set.
    push_neg at ok
    obtain ⟨x, y, g, ho⟩ := ok
    have contain : actual ⊆ univ.filter (fun w => sel w x) ∪ univ.filter (fun w => sel w y) := by
      intro w hw
      have h := (mem_filter.mp hw).2.2 x y g
      by_cases hx : sel w x
      · exact mem_union_left _ (mem_filter.mpr ⟨mem_univ _, hx⟩)
      by_cases hy : sel w y
      · exact mem_union_right _ (mem_filter.mpr ⟨mem_univ _, hy⟩)
      exact (ho ((tail w x y hx hy).mp h)).elim
    have bound := (card_le_card contain).trans
      ((card_union_le _ _).trans (Nat.add_le_add (one x) (one y)))
    omega

#print axioms insertion
end OrderingPrefix

namespace OrderingPrefix

/-- p r z is U_m(z)/(m^2 z) with m=2^r, extended by 1 at zero. -/
def p : ℕ → ℝ → ℝ
  | 0, _ => 1
  | r + 1, z => p r z * (1 - 4^r * z * p r z)

theorem rangeP (r : ℕ) (z : ℝ) (hz : 0 ≤ z) (h1 : z ≤ 1) :
    0 ≤ p r z ∧ p r z ≤ 1 ∧ 4^r * z * p r z ≤ 1 := by
  induction r with
  | zero => simpa [p] using h1
  | succ r ih =>
    obtain ⟨a, b, c⟩ := ih
    have nonneg : 0 ≤ 4^r * z * p r z :=
      mul_nonneg (mul_nonneg (pow_nonneg (by norm_num) _) hz) a
    rw [p, pow_succ]
    refine ⟨mul_nonneg a (sub_nonneg.mpr c), ?_, ?_⟩
    · exact (mul_le_of_le_one_right a (sub_le_self _ nonneg)).trans b
    · nlinarith only [sq_nonneg (1 - 2 * (4:ℝ)^r * z * p r z)]

theorem smallResidual (r : ℕ) (z : ℝ) (hz : 0 ≤ z) (h1 : z ≤ 1) :
    0 ≤ z - z*(1-p r z)^2 ∧ (4:ℝ)^r * (z - z*(1-p r z)^2) ≤ 2 := by
  obtain ⟨a, b, c⟩ := rangeP r z hz h1
  rw [show z - z*(1-p r z)^2 = z*p r z*(2-p r z) by ring]
  have u : 0 ≤ 2 - p r z := by linarith
  refine ⟨mul_nonneg (mul_nonneg hz a) u, ?_⟩
  rw [← mul_assoc, ← mul_assoc]
  exact (mul_le_of_le_one_left u c).trans (sub_le_self _ a)

/-- Algebra of the final bound after aggregation of the template errors. -/
theorem finalLoad (s b z v : ℝ) (hs : 0 ≤ s) (hs' : s ≤ 1)
    (hb : 0 ≤ b) (hb' : b ≤ 2) (hz : 0 ≤ z) (hz' : z ≤ 1) (r : ℕ)
    (err : |v - 5*s*b*(z - z*(1-p r z)^2)| * 4^r ≤ 1) :
    |v| * 4^r ≤ 21 := by
  obtain ⟨a, c⟩ := smallResidual r z hz hz'
  let d := z - z*(1-p r z)^2
  have h : 0 ≤ 5*s*b := mul_nonneg (mul_nonneg (by norm_num) hs) hb
  have h' : 5*s*b ≤ 10 := by nlinarith
  have term := mul_le_mul_of_nonneg_left c h
  have triangle : |v| ≤ |v - 5*s*b*d| + 5*s*b*d := by
    have hx := abs_add_le (v - 5*s*b*d) (5*s*b*d)
    rw [sub_add_cancel, abs_of_nonneg (mul_nonneg h a)] at hx
    exact hx
  have step := mul_le_mul_of_nonneg_right triangle (pow_nonneg (by norm_num : (0:ℝ) ≤ 4) r)
  dsimp [d] at step
  linarith only [step, err, term, h']

#print axioms rangeP
#print axioms smallResidual
#print axioms finalLoad
end OrderingPrefix
