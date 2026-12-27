import Returns

/-! The two projections can use the same endpoint at every depth.
All masses here can be left unnormalized. The kernels p are the
original masses restricted to good edges. J can be smaller. -/
namespace Excursions
open Finset Surviving
noncomputable section

variable {U V : Type*} [Fintype U] [Fintype V]

/-- Fix an event on the first side. A already includes the retained
row condition. R and C give the allowed steps along retained edges.
At any visited column C only permits rows from the same event. -/
theorem excursion (p : U → V → ℝ) (hp : ∀ u v, 0 ≤ p u v)
    (A : Finset U) (R : U → Finset V) (C : V → Finset U)
    (ret : ∀ v, C v ⊆ A)
    (r : U → ℝ) (c : V → ℝ)
    (rows : ∀ u ∈ A, r u + r u < ∑ v ∈ R u, p u v)
    (cols : ∀ u ∈ A, ∀ v ∈ R u, c v + c v < ∑ w ∈ C v, p w v)
    (f : Bool → ℕ → U → ℝ) (g : Bool → ℕ → V → ℝ)
    (τ : ℝ) (K : ℕ)
    (coarse : ∀ i k, k < K → ∀ u ∈ A, tail (p u) (f i (k+1) u) (g i k) τ ≤ r u)
    (fine : ∀ i k, k < K → ∀ v, tail (fun w => p w v) (g i k v) (f i k) τ ≤ c v)
    (k : ℕ) (hk : k ≤ K) (u : U) (hu : u ∈ A) :
    ∃ w ∈ A, ∀ i, |f i k u - f i 0 w| ≤ 2 * (k : ℝ) * τ := by
  induction k generalizing u with
  | zero => exact ⟨u, hu, by simp⟩
  | succ k ih =>
    have lt : k < K := hk
    obtain ⟨v, hv, _, h₀, h₁⟩ := witness (p u) (R u) _ _ _ _ _ _ _ _ (hp u)
      (coarse false k lt u hu) (coarse true k lt u hu) (rows u hu)
    obtain ⟨w, hw, _, h₂, h₃⟩ := witness (fun a => p a v) (C v) _ _ _ _ _ _ _ _
      (fun a => hp a v) (fine false k lt v) (fine true k lt v) (cols u hu v hv)
    obtain ⟨z, hz, hz'⟩ := ih lt.le w (ret v hw)
    refine ⟨z, hz, fun i => ?_⟩
    have hleft : |f i (k+1) u - g i k v| ≤ τ := by cases i <;> assumption
    have hright : |g i k v - f i k w| ≤ τ := by cases i <;> assumption
    rw [Nat.cast_succ]
    linarith only [hleft, hright, hz' i,
      abs_sub_le (f i (k+1) u) (g i k v) (f i k w),
      abs_sub_le (f i (k+1) u) (f i k w) (f i 0 z)]

#print axioms excursion
end
end Excursions
