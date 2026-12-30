import Mathlib.Algebra.Order.Chebyshev
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Option
import Mathlib.Data.Fintype.Pi
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

/-!
An affine list with arbitrary separate row and column features. On each
selected entry the output must have the sign of every coordinate product.
A common color on four corners cannot have both corresponding bits change.
-/
namespace WitnessTransfer

abbrev Word (n : ℕ) := Fin n → Bool

def sign (a b : Bool) : ℝ := if a = b then 1 else -1

theorem noSquare (x y s t : Bool) (a b c d : ℝ)
    (hxs : 0 < sign x s * (a + c)) (hxt : 0 < sign x t * (a + d))
    (hys : 0 < sign y s * (b + c)) (hyt : 0 < sign y t * (b + d))
    (h : x ≠ y) : s = t := by
  by_contra h'
  cases x <;> cases y <;> cases s <;> cases t <;>
    simp [sign] at * <;> linarith

variable {n : ℕ} {C : Type}
variable (choose : Word n → Word n → C)

/-- All rows having the given color in a fixed column. -/
abbrev Rows (p : Word n × C) := { x : Word n // choose x p.1 = p.2 }

abbrev Pairs := Σ p : Word n × C, Rows choose p × Rows choose p

def forget : (Σ p, Rows choose p) ≃ Word n × Word n where
  toFun w := (w.1.1, w.2.1)
  invFun w := ⟨(w.1, choose w.2 w.1), w.2, rfl⟩
  left_inv := by
    rintro ⟨⟨s, k⟩, x, hx⟩
    change choose x s = k at hx
    subst k
    rfl
  right_inv := by intro w; rfl

/-- The code stores the first row bit, and either a shared column bit
    when the two rows agree or a marker when they differ. -/
def letter (x y s : Bool) : Bool × Option Bool :=
  (x, if x = y then some s else none)

theorem unletter {x y s u v t : Bool} (h : letter x y s = letter u v t) :
    x = u ∧ y = v ∧ (x = y → s = t) := by
  cases x <;> cases y <;> cases u <;> cases v <;>
    simp_all [letter]

def pack (w : Pairs choose) : C × (Fin n → Bool × Option Bool) :=
  (w.1.2, fun i => letter (w.2.1.1 i) (w.2.2.1 i) (w.1.1 i))

variable (A B : C → Word n → Fin n → ℝ)
variable (ok : ∀ x s i, 0 < sign (x i) (s i) *
    (A (choose x s) x i + B (choose x s) s i))

include ok in
theorem packInj : Function.Injective (pack choose) := by
  rintro ⟨⟨s, k⟩, ⟨x, hx⟩, ⟨y, hy⟩⟩ ⟨⟨t, l⟩, ⟨u, hu⟩, ⟨v, hv⟩⟩ heq
  obtain ⟨hkl, he⟩ := Prod.mk.inj heq
  change k = l at hkl
  subst l
  have hh (i : Fin n) := unletter (x := x i) (y := y i) (s := s i)
    (u := u i) (v := v i) (t := t i) (congrFun he i)
  have hxu : x = u := funext fun i => (hh i).1
  have hyv : y = v := funext fun i => (hh i).2.1
  subst u v
  change choose x s = k at hx
  change choose y s = k at hy
  change choose x t = k at hu
  change choose y t = k at hv
  have hst : s = t := by
    funext i
    by_cases h : x i = y i
    · exact (hh i).2.2 h
    apply noSquare _ _ _ _ (A k x i) (A k y i) (B k s i) (B k t i) _ _ _ _ h
    · simpa only [hx] using ok x s i
    · simpa only [hu] using ok x t i
    · simpa only [hy] using ok y s i
    · simpa only [hv] using ok y t i
  subst t
  rfl

open Fintype

variable [Fintype C] [DecidableEq C]

include ok in
theorem listBound : 4^n ≤ (card C)^2 * 3^n := by
  have cs := sq_sum_le_card_mul_sum_sq (s := Finset.univ)
    (f := fun p => card (Rows choose p))
  have sz := card_congr (forget choose)
  rw [card_sigma] at sz
  have upper := card_le_of_injective (pack choose) (packInj choose A B ok)
  have count : (card (Word n × Word n)) ^ 2 ≤
      card (Word n × C) * card (Pairs choose) := by
    rw [← sz]
    simpa only [Pairs, Fintype.card_sigma, Fintype.card_prod, Finset.card_univ,
      Nat.cast_id, pow_two] using cs
  have h := count.trans (Nat.mul_le_mul_left _ upper)
  simp only [Word, card_prod, card_fun, card_bool, card_option, card_fin] at h
  apply Nat.le_of_mul_le_mul_left _ (show 4^n > (0:ℕ) from by positivity)
  calc
    4^n * 4^n = (2^n * 2^n)^2 := by rw [← mul_pow 2 2 n, pow_two]; rfl
    _ ≤ _ := h
    _ = 4^n * (card C ^ 2 * 3^n) := by
      rw [show (2 + 1 : ℕ) = 3 from rfl, mul_pow 2 3, show (4:ℕ)^n = 2^n * 2^n from
        (mul_pow 2 2 n)]
      rw [pow_two]
      ac_rfl

#print axioms WitnessTransfer.noSquare
#print axioms WitnessTransfer.unletter
#print axioms WitnessTransfer.packInj
#print axioms WitnessTransfer.listBound

end WitnessTransfer
