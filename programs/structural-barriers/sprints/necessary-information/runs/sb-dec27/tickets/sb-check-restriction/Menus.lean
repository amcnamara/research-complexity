import Mathlib.Algebra.Order.BigOperators.Expect
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

/-! The supplier can use an array-dependent first message. Only the
empirical maximum is compared through the sequence of color changes.
After charging selection on the sample, a single reference array works
for all selections in the mean. Its message depends on the supplier
selection alone. All finite draws are indexed by elementary outcomes. -/

noncomputable section
open Finset
open scoped BigOperators Classical
namespace RestrictionCheck
variable {S A B Ω M : Type} [Fintype S] [Fintype A] [Fintype B] [Fintype Ω] [Fintype M]
  [Nonempty S] [Nonempty B] [Nonempty Ω] [Nonempty M]

def pick (f : M → ℝ) : M :=
  Classical.choose (univ.exists_max_image f univ_nonempty)

def best (f : M → ℝ) : ℝ := f (pick f)

theorem le_best (f : M → ℝ) (m : M) : f m ≤ best f :=
  (Classical.choose_spec (univ.exists_max_image f univ_nonempty)).2 m (mem_univ _)

private theorem walk (h : ℕ → ℝ) (n : ℕ) (ε : ℝ)
    (step : ∀ j < n, h j ≤ h (j+1) + ε) :
    h 0 ≤ h n + n * ε := by
  induction n with
  | zero => simp
  | succ n ih =>
    have k := ih fun j hj => step j (Nat.lt_succ_of_lt hj)
    rw [Nat.cast_succ]
    linarith only [k, step n (Nat.lt_succ_self _)]

private theorem fresh (g : B → Ω → M → ℝ) (τ : ℝ)
    (bias : ∀ b (m : Ω → M),
      (𝔼 z, g b z (m z)) ≤ (𝔼 z, 𝔼 w, g b w (m z)) + τ) :
    (𝔼 z, 𝔼 b, best (g b z)) ≤ (𝔼 b, best (fun m => 𝔼 z, g b z m)) + τ := by
  rw [expect_comm, ← Fintype.expect_const (ι := B) τ, ← expect_add_distrib]
  refine expect_le_expect fun b _ => ?_
  refine (bias b fun z => pick (g b z)).trans (add_le_add_right ?_ _)
  exact (expect_le_expect (s := univ)
    (fun z _ => le_best (fun m => 𝔼 w, g b w m) (pick (g b z)))).trans_eq
      (Fintype.expect_const _)

/-- The only choice that sees a sampled query vector is inside the
empirical comparison and the bias estimate. In the conclusion b is
common and the reference message sees only s. -/
theorem transfer (f : S → A → Ω → M → ℝ) (g : S → B → Ω → M → ℝ)
    (send : S → A → M) (h : S → Ω → ℕ → ℝ) (n : ℕ) (ε τ : ℝ)
    (start : ∀ s z, (𝔼 a, best (f s a z)) = h s z 0)
    (step : ∀ s z j, j < n → h s z j ≤ h s z (j+1) + ε)
    (stop : ∀ s z, h s z n = 𝔼 b, best (g s b z))
    (bias : ∀ s b (m : Ω → M),
      (𝔼 z, g s b z (m z)) ≤ (𝔼 z, 𝔼 w, g s b w (m z)) + τ) :
    ∃ (b : B) (msg : S → M),
      (𝔼 s, 𝔼 a, 𝔼 z, f s a z (send s a)) ≤
        (𝔼 s, 𝔼 z, g s b z (msg s)) + τ + n * ε := by
  let value (s : S) (b : B) := best (fun m => 𝔼 z, g s b z m)
  have per (s : S) : (𝔼 a, 𝔼 z, f s a z (send s a)) ≤
      (𝔼 b, value s b) + τ + n * ε := by
    rw [expect_comm]
    have localStep (z : Ω) : (𝔼 a, f s a z (send s a)) ≤
        (𝔼 b, best (g s b z)) + n * ε := by
      have a := walk (h s z) n ε (step s z)
      rw [← start s z, stop s z] at a
      exact (expect_le_expect (fun i _ => le_best (f s i z) (send s i))).trans a
    have e := expect_le_expect (s := univ) fun z _ => localStep z
    rw [expect_add_distrib, Fintype.expect_const] at e
    exact e.trans (add_le_add_right (fresh (g s) τ (bias s)) _)
  have all := expect_le_expect (s := univ) fun s _ => per s
  rw [expect_add_distrib, expect_add_distrib, Fintype.expect_const,
    Fintype.expect_const, expect_comm _ _ value] at all
  let score (b : B) := 𝔼 s, value s b
  have bound : (𝔼 b, score b) ≤ best score :=
    (expect_le_expect (s := univ) (fun b _ => le_best score b)).trans_eq
      (Fintype.expect_const _)
  refine ⟨pick score, fun s => pick (fun m => 𝔼 z, g s (pick score) z m), ?_⟩
  exact all.trans (add_le_add_right (add_le_add_right bound τ) _)

#print axioms transfer
end RestrictionCheck
