import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

/- Coordinates are read most significant bit first. For each stopped block
   we count positions in its left half that disagree with their partners
   in the right half, normalized by the size of the whole block. -/
namespace SparseStops

noncomputable section

def Cube : ℕ → Type
  | 0 => Unit
  | d + 1 => Bool × Cube d

abbrev Color (d : ℕ) := Cube d → Bool

def half {d : ℕ} (c : Color (d + 1)) (b : Bool) : Color d :=
  fun u => c (b, u)

def density : (d : ℕ) → Color d → ℝ
  | 0, c => if c () then 1 else 0
  | d + 1, c => (density d (half c false) + density d (half c true)) / 2

def diff : (d : ℕ) → Color d → Color d → ℝ
  | 0, c, e => if c () = e () then 0 else 1
  | d + 1, c, e =>
    (diff d (half c false) (half e false) + diff d (half c true) (half e true)) / 2

theorem mismatch (d : ℕ) (c e : Color d) :
    |density d c - density d e| ≤ diff d c e := by
  induction d with
  | zero =>
    simp only [density, diff]
    cases c () <;> cases e () <;> simp
  | succ d ih =>
    have h₀ := abs_le.mp (ih (half c false) (half e false))
    have h₁ := abs_le.mp (ih (half c true) (half e true))
    rw [density, density, diff, abs_le]
    constructor <;> linarith

def variance (p : ℝ) : ℝ := p * (1 - p)

def selected (δ : ℝ) : (d : ℕ) → Color d → ℝ
  | 0, _ => 0
  | d + 1, c =>
    let l := half c false
    let r := half c true
    if δ ≤ |density d l - density d r| / 2 then diff d l r / 2
    else (selected δ d l + selected δ d r) / 2

private theorem merge (x y a b h δ : ℝ) (pos : 0 ≤ δ)
    (small : |x - y| / 2 < δ)
    (l : 4 * δ * (variance x - h * δ^2) ≤ a)
    (r : 4 * δ * (variance y - h * δ^2) ≤ b) :
    4 * δ * (variance ((x+y)/2) - (h+1) * δ^2) ≤ (a+b)/2 := by
  have bd : (x-y)^2 ≤ (2*δ)^2 := by
    have hlo := neg_le_abs (x-y)
    have hhi := le_abs_self (x-y)
    have s := mul_nonneg (show 0 ≤ 2*δ - (x-y) by linarith)
      (show 0 ≤ 2*δ + (x-y) by linarith)
    linarith
  unfold variance at *
  linarith only [l, r, mul_le_mul_of_nonneg_left bd pos]

theorem stopping (δ : ℝ) (pos : 0 ≤ δ) (d : ℕ) (c : Color d) :
    4 * δ * (variance (density d c) - (d : ℝ) * δ^2) ≤ selected δ d c := by
  induction d with
  | zero =>
    simp only [selected, density, variance]
    cases c () <;> simp
  | succ d ih =>
    rw [selected, density, Nat.cast_succ]
    split
    · rename_i stop
      have bd : ∀ p : ℝ, variance p - ((d : ℝ)+1)*δ^2 ≤ 1/4 := by
        intro p
        unfold variance
        have hd : 0 ≤ (d : ℝ) + 1 := by exact_mod_cast Nat.zero_le (d+1)
        linarith only [sq_nonneg (p-1/2), mul_nonneg hd (sq_nonneg δ)]
      have hi := bd ((density d (half c false) + density d (half c true))/2)
      linarith only [mul_le_mul_of_nonneg_left hi pos, stop,
        mismatch d (half c false) (half c true)]
    · rename_i cont
      exact merge _ _ _ _ _ _ pos (lt_of_not_ge cont) (ih _) (ih _)

/-- Here s is the positive square root of the depth. The normalization
    includes the factor one half for taking only one index per pair. -/
theorem balanced (d : ℕ) (c : Color d) (s : ℝ) (hs : 0 < s) (sq : s^2 = (d : ℝ))
    (lo : 1/8 ≤ density d c) (hi : density d c ≤ 7/8) :
    3/(64*s) ≤ selected (1/(4*s)) d c := by
  have den : 0 < 4*s := mul_pos (by norm_num) hs
  have pos := (one_div_pos.mpr den).le
  apply le_trans _ (stopping _ pos d c)
  have v : 7/64 ≤ variance (density d c) := by
    unfold variance
    linarith only [mul_nonneg (sub_nonneg.mpr lo) (sub_nonneg.mpr hi)]
  have loss : (d : ℝ)*(1/(4*s))^2 = 1/16 := by
    rw [← sq]
    field_simp
    ring
  rw [loss]
  calc
    _ = 4 * (1/(4*s)) * (7/64 - 1/16) := by ring
    _ ≤ _ := mul_le_mul_of_nonneg_left (sub_le_sub v le_rfl)
      (mul_nonneg (by norm_num) pos)

#print axioms mismatch
#print axioms stopping
#print axioms balanced
end
end SparseStops
