import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

/-! A shared bit cannot answer distinct nonconstant tests that vanish at the
same label. The moment and entropy arguments in the note are by hand. -/
namespace BinaryPrice

theorem normalized {L : Type*} (base : L) (t u a : L → Bool)
    (g h : Bool → Bool)
    (ht : t base = false) (hu : u base = false)
    (nt : ∃ x, t x = true) (nu : ∃ x, u x = true)
    (gt : ∀ x, g (a x) = t x) (hu' : ∀ x, h (a x) = u x) :
    t = u := by
  have g0 : g (a base) = false := (gt base).trans ht
  have h0 : h (a base) = false := (hu' base).trans hu
  obtain ⟨x, hx⟩ := nt
  obtain ⟨y, hy⟩ := nu
  have g1 : g (a x) = true := (gt x).trans hx
  have h1 : h (a y) = true := (hu' y).trans hy
  funext z
  rw [← gt z, ← hu' z]
  cases hb : a base <;> cases hx' : a x <;> cases hy' : a y <;>
    cases hz : a z <;> simp_all

theorem forcedLabels {L M : Type*} (s : L → M)
    (dist : ∀ x y, x ≠ y → ∃ f : M → Bool, f (s x) ≠ f (s y)) :
    Function.Injective s := by
  intro x y same
  by_contra different
  obtain ⟨f,hf⟩ := dist x y different
  exact hf (congrArg f same)

theorem supplierLoss (a p n : ℝ) (hn : 0 < n) (hp : 128*p ≤ n)
    (hs : 2*n*a^2 ≤ p) : a ≤ 1/16 := by
  by_contra! hc
  have big : 1/256 < a^2 := by nlinarith [sq_nonneg (a-1/16)]
  nlinarith only [hs, hp, mul_lt_mul_of_pos_left big hn]

theorem reportCost (a c T q : ℝ) (ha : a ≤ 1/16) (ht : 0 < T)
    (h : (2:ℝ)/3 ≤ 1/2 + a + c) (hc : 2*T*c^2 ≤ q) : T/48 < q := by
  have big : 1/96 < c^2 := by nlinarith [sq_nonneg (c-5/48)]
  nlinarith only [hc, mul_lt_mul_of_pos_left big ht]

#print axioms normalized
#print axioms forcedLabels
#print axioms supplierLoss
#print axioms reportCost
end BinaryPrice
