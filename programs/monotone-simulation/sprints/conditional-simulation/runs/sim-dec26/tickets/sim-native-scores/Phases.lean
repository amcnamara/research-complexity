import Mathlib.Data.Real.Sqrt
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! Finite core of the conservative counterexample. -/
namespace PhaseTests
open Finset
variable {E V : Type*}

/-- Vertex v occurs only at e among the rows in S. -/
def leaf (N : E → Set V) (S : Finset E) (e : E) (v : V) : Prop :=
  v ∈ N e ∧ ∀ f ∈ S, v ∈ N f → f = e

/-- One coloring simultaneously witnesses a private vertex of each color
for every nonempty subset of the selected rows. -/
theorem two_colors (N : E → Set V) (S : Finset E)
    (peel : ∀ A ⊆ S, A.Nonempty → ∃ e ∈ A, ∃ a b : V,
        a ≠ b ∧ leaf N A e a ∧ leaf N A e b) :
    ∃ red : Set V, ∀ A ⊆ S, A.Nonempty → ∃ e ∈ A, ∃ a b : V,
        a ∈ red ∧ b ∉ red ∧ leaf N A e a ∧ leaf N A e b := by
  classical
  induction S using Finset.strongInductionOn with
  | _ S ih =>
    by_cases hS : S.Nonempty
    · obtain ⟨e, he, a, b, hab, ha, hb⟩ := peel S (Subset.refl _) hS
      obtain ⟨red, works⟩ := ih (S.erase e) (erase_ssubset he)
        (fun A hA => peel A (hA.trans (erase_subset _ _)))
      refine ⟨{v | v = a ∨ (v ≠ b ∧ v ∈ red)}, ?_⟩
      intro A sub nonempty
      by_cases useE : e ∈ A
      · refine ⟨e, useE, a, b, Or.inl rfl, ?_, ⟨ha.1, ?_⟩, ⟨hb.1, ?_⟩⟩
        · simp [Ne.symm hab]
        · exact fun f hf => ha.2 f (sub hf)
        · exact fun f hf => hb.2 f (sub hf)
      · have smaller : A ⊆ S.erase e := fun f hf =>
          mem_erase.mpr ⟨fun eq => useE (eq ▸ hf), sub hf⟩
        obtain ⟨f, hf, x, y, xr, yr, hx, hy⟩ := works A smaller nonempty
        have ne := (mem_erase.mp (smaller hf)).1
        have xb : x ≠ b := fun eq => ne (hb.2 f (sub hf) (eq ▸ hx.1))
        have ya : y ≠ a := fun eq => ne (ha.2 f (sub hf) (eq ▸ hy.1))
        exact ⟨f, hf, x, y, Or.inr ⟨xb, xr⟩, fun h => h.elim ya (fun z => yr z.2), hx, hy⟩
    · exact ⟨∅, fun A hA h => (hS (h.mono hA)).elim⟩

/-- Sum the local comparison over nonnegative cylinder coefficients. -/
theorem score_transfer (I : Finset E) (w planted fair : E → ℝ)
    {C cap : ℝ} (nC : 0 ≤ C) (nw : ∀ i ∈ I, 0 ≤ w i)
    (localBound : ∀ i ∈ I, planted i ≤ C * fair i)
    (budget : ∑ i ∈ I, w i * fair i ≤ cap) :
    ∑ i ∈ I, w i * planted i ≤ C * cap := by
  calc
    _ ≤ ∑ i ∈ I, w i * (C * fair i) := sum_le_sum fun i hi =>
      mul_le_mul_of_nonneg_left (localBound i hi) (nw i hi)
    _ = C * ∑ i ∈ I, w i * fair i := by
      rw [mul_sum]
      exact sum_congr rfl fun _ _ => by ring
    _ ≤ C * cap := mul_le_mul_of_nonneg_left budget nC

/-- The two signed count deviations have enough slack to take the
second moment in each color. The magnitudes are in [0,sqrt(n)/8]. -/
theorem tilt_slack {x y a b n : ℝ}
    (ha : 64 * a ^ 2 ≤ n) (hb : 64 * b ^ 2 ≤ n) :
    8 * (2 * (a * x - b * y)) ^ 2 ≤ n * (x ^ 2 + y ^ 2) := by
  linarith only [mul_le_mul_of_nonneg_right ha (sq_nonneg x),
    mul_le_mul_of_nonneg_right hb (sq_nonneg y), sq_nonneg (a*x+b*y)]

/-- Once the row signs have been prescribed, separate the two products
without assuming independence between colors. -/
theorem colors_bound (S : Finset E) (r b : E → ℝ)
    {U V : ℝ} (nu : 0 ≤ U) (nv : 0 ≤ V)
    (red : ∑ i ∈ S, r i ^ 2 ≤ U ^ 2)
    (blue : ∑ i ∈ S, b i ^ 2 ≤ V ^ 2) :
    ∑ i ∈ S, r i * b i ≤ U * V := by
  have c : (∑ i ∈ S, r i * b i) ^ 2 ≤ (U * V) ^ 2 := by
    rw [mul_pow]
    exact (sum_mul_sq_le_sq_mul_sq S r b).trans
      (mul_le_mul red blue (sum_nonneg fun _ _ => sq_nonneg _) (sq_nonneg _))
  nlinarith only [c, mul_nonneg nu nv]

#print axioms tilt_slack
#print axioms colors_bound
#print axioms two_colors
#print axioms score_transfer
end PhaseTests
