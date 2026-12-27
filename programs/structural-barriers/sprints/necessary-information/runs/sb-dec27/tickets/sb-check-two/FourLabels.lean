import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fin.Tuple.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring


/-!
A finite-law test that needs no diagonalization. The two conditional
averages are specified by their identities against arbitrary observables.
The law can include a fresh common tape and can be restricted to a
publicly flagged event before specifying the averages.
-/
namespace FourLabels

variable {Ω U V : Type*} [Fintype Ω]

def projects (w v : Ω → ℝ) (side : Ω → U) (mean : U → ℝ) : Prop :=
  ∀ φ : U → ℝ, ∑ i, w i * ((v i - mean (side i)) * φ (side i)) = 0

theorem residual (f d r g : ℝ) (hf : f^2 ≤ f) (hd : d^2 ≤ d) :
    24*d*f - 32*d*g ≤ 1 + (f-r)*(8-16*r+16*d) + (r-g)*(16+32*f-64*g) := by
  nlinarith only [hf, hd, sq_nonneg (2*f+4*r-8*g+1-2*d)]

theorem perLabel (w : Ω → ℝ) (u : Ω → U) (v : Ω → V)
    (f g : U → ℝ) (d r : V → ℝ)
    (hw : ∀ i, 0 ≤ w i) (mass : ∑ i, w i = 1)
    (hf : ∀ i, f i ^ 2 ≤ f i) (hd : ∀ i, d i ^ 2 ≤ d i)
    (hr : projects w (f ∘ u) v r) (hg : projects w (r ∘ v) u g) :
    24 * (∑ i, w i * (d (v i) * f (u i))) -
    32 * (∑ i, w i * (d (v i) * g (u i))) ≤ 1 := by
  have h := hr (fun j => 8 - 16*r j + 16*d j)
  have k := hg (fun j => 16 + 32*f j - 64*g j)
  simp only [Function.comp_apply] at h k
  rw [Finset.mul_sum, Finset.mul_sum, ← Finset.sum_sub_distrib]
  calc
    _ ≤ ∑ i, (w i +
        w i * ((f (u i) - r (v i)) * (8 - 16*r (v i) + 16*d (v i))) +
        w i * ((r (v i) - g (u i)) * (16 + 32*f (u i) - 64*g (u i)))) := by
      apply Finset.sum_le_sum
      intro i _
      have a := residual _ _ (r (v i)) (g (u i)) (hf (u i)) (hd (v i))
      linarith only [mul_le_mul_of_nonneg_left a (hw i)]
    _ = 1 := by rw [Finset.sum_add_distrib, Finset.sum_add_distrib, h, k, mass]; ring

theorem score (w : Ω → ℝ) (u : Ω → U) (v : Ω → V)
    (f g : Fin 4 → U → ℝ) (d r : Fin 4 → V → ℝ)
    (hw : ∀ i, 0 ≤ w i) (mass : ∑ i, w i = 1)
    (hf : ∀ a i, f a i ^ 2 ≤ f a i) (hd : ∀ a i, d a i ^ 2 ≤ d a i)
    (hr : ∀ a, projects w (f a ∘ u) v (r a))
    (hg : ∀ a, projects w (r a ∘ v) u (g a)) :
    (∑ a, ∑ i, w i * (d a (v i) * f a (u i))) -
    4/3 * (∑ a, ∑ i, w i * (d a (v i) * g a (u i))) ≤ 1/6 := by
  have t := Finset.sum_le_sum (s := Finset.univ) (fun a _ =>
    perLabel w u v (f a) (g a) (d a) (r a) hw mass (hf a) (hd a) (hr a) (hg a))
  rw [Finset.sum_sub_distrib, ← Finset.mul_sum, ← Finset.mul_sum] at t
  simp only [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul] at t
  norm_num at t
  linarith only [t]

/-- If the original test must accept and all but mass b of the redraws
    must reject, exceptional mass b must reach one sixteenth. -/
theorem gate (p r b : ℝ) (h : p - 4/3*r ≤ 1/6)
    (hp : 2/3 ≤ p) (hr : r ≤ (1-b)/3 + b) : 1/16 ≤ b := by
  linarith

#print axioms residual
#print axioms perLabel
#print axioms score
#print axioms gate
end FourLabels
