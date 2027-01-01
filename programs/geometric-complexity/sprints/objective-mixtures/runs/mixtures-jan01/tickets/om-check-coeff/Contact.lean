import Mathlib.Data.Real.Basic
import Mathlib.LinearAlgebra.Span.Basic
import Mathlib.Topology.Instances.Real.Lemmas
import Mathlib.Topology.Order.Compact
import Mathlib.Topology.Algebra.Ring.Real
import Mathlib.Topology.Sequences
import Mathlib.Topology.Algebra.Monoid
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Local checks of the coefficient obstruction for exact common contacts. -/
namespace Contact
open Finset Filter Topology

/-- The coordinate of any positive-marker ray is forced on the entire
    ambient space. Only the spanning contacts must have nonnegative
    coordinates. This does not require a bound on the choice of basis. -/
theorem forced {V : Type*} [AddCommGroup V] [Module ℝ V]
    (m c : V →ₗ[ℝ] ℝ) (F : Set V) (v : V)
    (spans : LinearMap.ker m ≤ Submodule.span ℝ F)
    (zero : ∀ w ∈ F, m w = 0)
    (positive : 0 < m v) (unit : c v = 1)
    (nc : ∀ w ∈ F, 0 ≤ c w)
    (part : ∀ w ∈ F, m v * c w ≤ m w) :
    ∀ x, m v * c x = m x := by
  have h : Submodule.span ℝ F ≤ LinearMap.ker c := by
    apply Submodule.span_le.mpr
    intro w hw
    apply LinearMap.mem_ker.mpr
    apply le_antisymm _ (nc w hw)
    by_contra! bad
    linarith [mul_pos positive bad, part w hw, zero w hw]
  intro x
  have k : (m v) • x - (m x) • v ∈ LinearMap.ker m := by
    rw [LinearMap.mem_ker, map_sub, map_smul, map_smul, smul_eq_mul, smul_eq_mul]
    ring
  have cz := LinearMap.mem_ker.mp (h (spans k))
  rw [map_sub, map_smul, map_smul, smul_eq_mul, smul_eq_mul, unit] at cz
  linarith

/-- No regularity or size assumption on the surcharges. -/
theorem discard {I : Type*} [Fintype I] [DecidableEq I]
    (c f M : I → ℝ) (t : ℝ) (z : I) (win : t = 0) :
    ∑ i ∈ univ.erase z, (c i + M i*t) * f i =
       (∑ i, c i*f i) - c z*f z := by
  simp only [win, mul_zero, add_zero]
  exact eq_sub_of_add_eq (sum_erase_add _ (fun i => c i*f i) (mem_univ z))

variable {I J B : Type*} [Fintype B]

/-- Take a limit of the nonnegative summands themselves. Their two by two
    minors still vanish and the sum is the prescribed limit table.
    The factors producing the summands can be unbounded. -/
theorem limitProducts [Fintype I] [Fintype J] (p : ℕ → B → I → J → ℝ) (g : I → J → ℝ) (M : ℝ)
    (nn : ∀ n b i j, 0 ≤ p n b i j)
    (bound : ∀ n i j, (∑ b, p n b i j) ≤ M)
    (cross : ∀ n b i j k l, p n b i j * p n b k l = p n b i l * p n b k j)
    (lim : ∀ i j, Tendsto (fun n => ∑ b, p n b i j) atTop (𝓝 (g i j))) :
    ∃ a : B → I → J → ℝ, (∀ b i j, 0 ≤ a b i j) ∧
      (∀ b i j k l, a b i j * a b k l = a b i l * a b k j) ∧
      (∀ i j, ∑ b, a b i j = g i j) := by
  let box : Set (B → I → J → ℝ) := Set.Icc 0 (fun _ _ _ => M)
  have mem (n : ℕ) : p n ∈ box := by
    refine ⟨fun b i j => nn n b i j, ?_⟩
    intro b i j
    exact (single_le_sum (f := fun c => p n c i j)
      (fun c _ => nn n c i j) (mem_univ b)).trans (bound n i j)
  obtain ⟨a, ha, φ, mono, conv⟩ :=
    (show IsCompact box from isCompact_Icc).tendsto_subseq mem
  have coord (b : B) (i : I) (j : J) :
      Tendsto (fun n => p (φ n) b i j) atTop (𝓝 (a b i j)) :=
    tendsto_pi_nhds.mp (tendsto_pi_nhds.mp (tendsto_pi_nhds.mp conv b) i) j
  refine ⟨a, fun b i j => ha.1 b i j, ?_, ?_⟩
  · intro b i j k l
    have t := (coord b i j).mul (coord b k l)
    simp only [cross _ b i j k l] at t
    exact tendsto_nhds_unique t ((coord b i l).mul (coord b k j))
  · intro i j
    have total : Tendsto (fun n => ∑ b, p (φ n) b i j) atTop (𝓝 (∑ b, a b i j)) :=
      tendsto_finset_sum univ (fun b _ => coord b i j)
    exact tendsto_nhds_unique total ((lim i j).comp mono.tendsto_atTop)

/-- The support of a limit summand is rectangular. If its two indicated
    entries are positive, neither crossing entry can vanish. -/
theorem support (a : I → J → ℝ) (nn : ∀ i j, 0 ≤ a i j)
    (minor : ∀ i j k l, a i j * a k l = a i l * a k j)
    (i k : I) (j l : J) (h : 0 < a i j) (p : 0 < a k l) :
    0 < a i l ∧ 0 < a k j := by
  have z := mul_pos h p
  rw [minor] at z
  exact ⟨pos_of_mul_pos_left z (nn k j), pos_of_mul_pos_right z (nn i l)⟩

/-- In a finite table all the limiting positive entries are covered.
    Every zero remains a zero in every summand. -/
theorem cover (a : B → I → J → ℝ) (g : I → J → ℝ)
    (nn : ∀ b i j, 0 ≤ a b i j)
    (total : ∀ i j, ∑ b, a b i j = g i j) (i : I) (j : J) :
    (0 < g i j ↔ ∃ b, 0 < a b i j) := by
  rw [← total i j]
  constructor
  · intro h
    by_contra! hz
    exact (not_le_of_gt h) (sum_nonpos (fun b _ => hz b))
  · rintro ⟨b, hb⟩
    exact sum_pos' (fun t _ => nn t i j) ⟨b, mem_univ b, hb⟩

#print axioms forced
#print axioms discard
#print axioms limitProducts
#print axioms support
#print axioms cover
end Contact
