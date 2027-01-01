import Mathlib.Data.Real.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Finset.Max
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.LinearAlgebra.Dual.Lemmas
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace DenseCover.Erasure

noncomputable def pairSum (g b i j k l : ℝ) :=
  -(3*g/2)*(i*k+j*l) + b*(i*l+j*k) - 2*g

theorem scalar (g b : ℝ) :
    (pairSum g b 1 1 (-1) (-1) + pairSum g b 1 (-1) (-1) 1 -
      pairSum g b 1 1 1 (-1) - pairSum g b (-1) 1 (-1) (-1))/6 = g := by
  unfold pairSum
  ring

theorem withinBlock (g b : ℝ) :
    (3*g - (pairSum g b 1 1 (-1) (-1) - pairSum g b 1 1 1 (-1)))/2 = b := by
  unfold pairSum
  ring

theorem betweenBlocks (a b c d : ℝ) :
    ((a+b+c+d) - (-a+b-c+d) - (-a-b+c+d) + (a-b-c+d))/4 = a := by ring

theorem fourProducts (g x y z : ℝ)
    (h₁ : -3*g/2+x+y+z=0) (h₂ : -3*g/2+x-y-z=0)
    (h₃ : -3*g/2-x+y-z=0) (h₄ : -3*g/2-x-y+z=0) :
    g=0 ∧ x=0 ∧ y=0 ∧ z=0 := by
  constructor; · linarith
  constructor; · linarith
  constructor <;> linarith

variable {ι κ V W : Type} [Fintype ι] [Fintype κ]
             [AddCommGroup V] [Module ℝ V] [AddCommGroup W] [Module ℝ W]

/-- T gives edge readings of signed masses on tight atoms and M is
    one third of total edge mass. Use only the annihilator premise. -/
theorem compensation (T : (ι → ℝ) →ₗ[ℝ] V) (M : V →ₗ[ℝ] ℝ) (t k : V)
    (hM : ∀ c, M (T c) = ∑ i, c i) (ht : M t = 1) (hk : M k = 0)
    (h : ∀ φ : Module.Dual ℝ V, φ ∈ T.range.dualAnnihilator → φ t = φ k) :
    ∃ c : ι → ℝ, T c = t-k ∧ ∑ i, c i = 1 := by
  have hr : t-k ∈ LinearMap.range T := by
    apply (Subspace.forall_mem_dualAnnihilator_apply_eq_zero_iff (LinearMap.range T) (t-k)).mp
    intro φ hf
    rw [map_sub, h φ hf, sub_self]
  obtain ⟨c, hc⟩ := hr
  refine ⟨c, hc, ?_⟩
  rw [← hM, hc, map_sub, ht, hk, sub_zero]

/-- Any finite family of signed tight corrections admits one positive
    scale below an arbitrary cap, with all background masses positive. -/
theorem uniform_step [Nonempty ι] [Nonempty κ] (μ : ι → ℝ) (c : κ → ι → ℝ)
    (hm : ∀ i, 0 < μ i) (cap : ℝ) (hc : 0 < cap) :
    ∃ ε : ℝ, 0 < ε ∧ ε < cap ∧ ∀ j i, 0 < μ i - ε*c j i := by
  let bound : κ × ι → ℝ := fun p => μ p.2 / (|c p.1 p.2|+1)
  obtain ⟨p, _, hp⟩ := Finset.exists_min_image Finset.univ bound Finset.univ_nonempty
  have hb : 0 < bound p := div_pos (hm _) (by linarith [abs_nonneg (c p.1 p.2)])
  let ε := min cap (bound p) / 2
  have epos : 0 < ε := half_pos (lt_min hc hb)
  have el : ε < min cap (bound p) := half_lt_self (lt_min hc hb)
  refine ⟨ε, epos, el.trans_le (min_le_left _ _), ?_⟩
  intro j i
  have hx : ε < bound (j, i) :=
    (el.trans_le (min_le_right _ _)).trans_le (hp (j, i) (Finset.mem_univ _))
  have ha : ε*(|c j i|+1) < μ i :=
    (lt_div_iff₀ (show 0 < |c j i|+1 by linarith [abs_nonneg (c j i)])).mp hx
  nlinarith [le_abs_self (c j i)]

theorem actual_row (T : (ι → ℝ) →ₗ[ℝ] V) (L : V →ₗ[ℝ] W)
    (μ c : ι → ℝ) (t k : V) (ε : ℝ)
    (hμ : ∑ i, μ i = 1) (hc : ∑ i, c i = 1)
    (ht : T c = t-k) (hk : L k = 0) :
    (∑ i, (μ i - ε*c i)) + ε = 1 ∧
    L (T (μ - ε • c) + ε • t) = L (T μ) := by
  constructor
  · rw [Finset.sum_sub_distrib, ← Finset.mul_sum, hμ, hc]
    ring
  · rw [map_sub, map_smul, ht, map_add, map_sub, map_smul, map_sub, hk, sub_zero,
        map_smul, sub_add_cancel]

#print axioms scalar
#print axioms withinBlock
#print axioms betweenBlocks
#print axioms fourProducts
#print axioms compensation
#print axioms uniform_step
#print axioms actual_row

end DenseCover.Erasure
