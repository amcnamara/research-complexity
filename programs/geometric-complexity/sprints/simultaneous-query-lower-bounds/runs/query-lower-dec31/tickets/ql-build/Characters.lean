import Layers
import Mathlib.Algebra.BigOperators.Group.Finset.Piecewise

/- Turn the coefficient identity into the common constrained Walsh measure.
   A subset represents the support of a binary vector. -/
namespace ShiftCharacters
open Finset Polynomial SignLayers
noncomputable section
variable {C₀ : Type} [Fintype C₀] [DecidableEq C₀]

def bit (z : Finset C₀) (i : C₀) : ℝ := if i ∈ z then -1 else 1
def sphere (z : Finset C₀) (k : ℕ) : ℝ :=
  ∑ a ∈ powersetCard k univ, ∏ i ∈ a, bit z i

theorem generating (z : Finset C₀) (k : ℕ) :
    sphere z k = ((1-X : ℝ[X])^z.card * (1+X)^(zᶜ.card)).coeff k := by
  have form : (1-X : ℝ[X])^z.card * (1+X)^(zᶜ.card) =
      ∏ i : C₀, (1 + C (bit z i) * X) := by
    have p : ∀ i, (1 + C (bit z i) * X) = if i ∈ z then (1-X : ℝ[X]) else (1+X) := by
      intro i
      by_cases h : i ∈ z <;> simp [bit, h, sub_eq_add_neg]
    simp_rw [p]
    rw [prod_ite]
    have filt : (univ.filter (fun i => i ∉ z)) = zᶜ := by ext; simp
    simp [filt]
  rw [form, prod_one_add, finset_sum_coeff]
  have power : powersetCard k (univ : Finset C₀) =
      univ.powerset.filter (fun a : Finset C₀ => a.card = k) := by ext; simp
  rw [sphere, power, sum_filter]
  apply sum_congr rfl
  intro a _
  rw [prod_mul_distrib, ← map_prod, prod_const, coeff_C_mul, coeff_X_pow]
  by_cases he : a.card = k <;> simp [he, Ne.symm, eq_comm]

theorem complement (z : Finset C₀) (b : ℕ) :
    sphere zᶜ (2*b) = sphere z (2*b) := by
  unfold sphere
  apply sum_congr rfl
  intro a ha
  have neg : ∀ i, bit zᶜ i = -bit z i := by
    intro i
    by_cases h : i ∈ z <;> simp [bit, h]
  simp_rw [neg]
  rw [prod_neg, (mem_powersetCard.mp ha).2, pow_mul]
  norm_num

theorem commonSphere {r : ℕ} (hs : Fintype.card C₀ = 4*r) (z : Finset C₀)
    (lo : r < z.card) (hi : z.card < 3*r) :
    ∑ i : Fin r, weight i * sphere z (2*node i) = 1 := by
  have aux (w : Finset C₀) (h : 2*r ≤ w.card) (h' : w.card < 3*r) :
      ∑ i : Fin r, weight i * sphere w (2*node i) = 1 := by
    let t := w.card - 2*r
    have ht : t < r := by unfold t; omega
    have hc : wᶜ.card = 2*r - t := by rw [card_compl, hs]; unfold t; omega
    have hw : w.card = 2*r+t := by unfold t; omega
    simp_rw [generating, hw, hc]
    exact interpolateWalsh r t ht
  by_cases h : 2*r ≤ z.card
  · exact aux z h hi
  · have h' : zᶜ.card = 4*r-z.card := by rw [card_compl, hs]
    have q := aux zᶜ (by omega) (by omega)
    simp_rw [complement] at q
    exact q

#print axioms generating
#print axioms complement
#print axioms commonSphere
end
end ShiftCharacters
