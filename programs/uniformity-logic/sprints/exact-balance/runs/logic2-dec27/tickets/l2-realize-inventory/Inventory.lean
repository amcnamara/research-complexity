import Mathlib.Algebra.BigOperators.Group.Finset.Lemmas
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Group.Equiv.Basic
import Mathlib.Algebra.Field.Rat

/-!
Fix one unlabelled type. Slots I are grouped by G. Each observation has
a dependence set f and a pattern in its support X f. The distribution
on each such support can depend on all conditioned data. No common
probability space over all the different f is assumed.
-/

namespace ConditionalInventory

/-- Removing a common core preserves equality in every count coordinate. -/
theorem removeCore {I : Type} [DecidableEq I] (w : I → ℕ)
    {a b c : Finset I} (ha : c ⊆ a) (hb : c ⊆ b)
    (eq : ∑ i ∈ a, w i = ∑ i ∈ b, w i) :
    ∑ i ∈ a \ c, w i = ∑ i ∈ b \ c, w i := by
  apply Nat.add_right_cancel (m := ∑ i ∈ c, w i)
  rw [Finset.sum_sdiff ha, Finset.sum_sdiff hb, eq]

variable {I G : Type} [AddGroup G] [Fintype G]

/-- A transitive action on the allowed patterns suffices. -/
theorem onePattern {X : Type} (shift : G → X → X)
    (act : ∀ g h x, shift g (shift h x) = shift (g + h) x)
    (onto : ∀ x y, ∃ h, shift h x = y)
    (petal : G → Finset I) (value : I → X → ℕ) (w : X → ℕ)
    (same : ∀ g z, ∑ i ∈ petal g, value i z = w z) (base z : X) :
    ∑ g, ∑ i ∈ petal g, value i (shift g z) =
      ∑ g, w (shift g base) := by
  obtain ⟨h, rfl⟩ := onto base z
  apply Fintype.sum_equiv (Equiv.addRight h)
  intro g
  change ∑ i ∈ petal g, value i (shift g (shift h base)) = w (shift (g + h) base)
  rw [act, same]

/-- The right hand side is one natural number, independent of all the
normalized laws. Use the conditional law on f for each observed event. -/
theorem fixedCount {F : Type} [Fintype F] {X : F → Type} [∀ f, Fintype (X f)]
    (shift : ∀ f, G → X f → X f)
    (act : ∀ f g h x, shift f g (shift f h x) = shift f (g + h) x)
    (onto : ∀ f x y, ∃ h, shift f h x = y)
    (petal : G → Finset I) (value : ∀ f, I → X f → ℕ) (w : ∀ f, X f → ℕ)
    (same : ∀ f g z, ∑ i ∈ petal g, value f i z = w f z)
    (base : ∀ f, X f) (d : ℕ)
    (μ : ∀ f, X f → ℚ) (prob : ∀ f, ∑ z, μ f z = 1) :
    (d : ℚ) + (∑ f, ∑ z, μ f z *
      ((∑ g, ∑ i ∈ petal g, value f i (shift f g z) : ℕ) : ℚ)) =
      ((d + ∑ f, ∑ g, w f (shift f g (base f)) : ℕ) : ℚ) := by
  rw [Nat.cast_add, Nat.cast_sum]
  apply congrArg ((d : ℚ) + ·)
  apply Finset.sum_congr rfl
  intro f _
  have h := onePattern (shift f) (act f) (onto f) petal (value f) (w f) (same f) (base f)
  simp only [h]
  rw [← Finset.sum_mul, prob, one_mul]

theorem length (N G : ℕ) :
    1 + G + (3 * N + 4) + (N + 1) + 1 + G + 1 = 4 * N + 8 + 2 * G := by
  omega

theorem fits (H N G : ℕ) (room : 2 + 2 * G ≤ H) :
    let ℓ := 4 * N + 8 + 2 * G
    let m := (H - 2 - 2 * G) / ℓ
    let post := H - (1 + G + m * ℓ) - 1
    G ≤ post ∧ 1 + G + m * ℓ + post + 1 = H := by
  have h := Nat.div_mul_le_self (H - 2 - 2 * G) (4 * N + 8 + 2 * G)
  dsimp
  omega

#print axioms removeCore
#print axioms onePattern
#print axioms fixedCount
#print axioms length
#print axioms fits
end ConditionalInventory
