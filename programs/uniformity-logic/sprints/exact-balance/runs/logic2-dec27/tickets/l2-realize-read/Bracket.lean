import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

/- The signed product estimate (6). Moments need only be nonnegative
   after multiplication by words in U-X and X-J through the given degree.
   No probability law on X, or positivity on arbitrary squares, is assumed. -/
namespace RealizeRead

noncomputable section

abbrev Seq := ℕ → ℝ

def lower (U : ℝ) (a : Seq) : Seq := fun i => U * a i - a (i+1)
def upper (J : ℝ) (a : Seq) : Seq := fun i => a (i+1) - J * a i
def factor (c : ℝ) (a : Seq) : Seq := fun i => a i - c * a (i+1)

def Good (J U : ℝ) : ℕ → Seq → Prop
  | 0, a => 0 ≤ a 0
  | n+1, a => 0 ≤ a 0 ∧ Good J U n (lower U a) ∧ Good J U n (upper J a)

/-- Evaluate a product of (1 - c X) by its coefficients against a. -/
def value : List ℝ → Seq → ℝ
  | [], a => a 0
  | c :: cs, a => value cs (factor c a)

def envelope (J U : ℝ) : List ℝ → ℝ
  | [] => 1
  | c :: cs => max |1-c*J| |1-c*U| * envelope J U cs

theorem linear (cs : List ℝ) (a b d : Seq) (p q r : ℝ)
    (h : ∀ i, p * a i = q * b i + r * d i) :
    p * value cs a = q * value cs b + r * value cs d := by
  induction cs generalizing a b d with
  | nil => exact h 0
  | cons c cs ih =>
    apply ih (factor c a) (factor c b) (factor c d)
    intro i
    unfold factor
    linear_combination h i - c * h (i+1)

theorem split (J U c : ℝ) (cs : List ℝ) (a : Seq) :
    (U-J) * value (c :: cs) a =
      (1-c*J) * value cs (lower U a) + (1-c*U) * value cs (upper J a) := by
  apply linear cs (factor c a)
  intro i
  unfold factor lower upper
  ring

/-- Nondegenerate case of (6), for unnormalized formal moments. -/
theorem product_bound (J U : ℝ) (sep : J < U) (cs : List ℝ)
    (a : Seq) (good : Good J U cs.length a) :
    |value cs a| ≤ envelope J U cs * a 0 := by
  induction cs generalizing a with
  | nil =>
    change 0 ≤ a 0 at good
    simp [value, envelope, abs_of_nonneg good]
  | cons c cs ih =>
    simp only [List.length_cons, Good] at good
    let X := (1-c*J) * value cs (lower U a)
    let Y := (1-c*U) * value cs (upper J a)
    have l : |X| ≤ envelope J U (c::cs) * lower U a 0 := by
      unfold X
      rw [abs_mul, envelope, mul_assoc]
      exact mul_le_mul (le_max_left ..) (ih _ good.2.1) (abs_nonneg _) (le_max_of_le_left (abs_nonneg _))
    have u : |Y| ≤ envelope J U (c::cs) * upper J a 0 := by
      unfold Y
      rw [abs_mul, envelope, mul_assoc]
      exact mul_le_mul (le_max_right ..) (ih _ good.2.2) (abs_nonneg _) (le_max_of_le_right (abs_nonneg _))
    apply le_of_mul_le_mul_left _ (sub_pos.mpr sep)
    calc
      (U-J)*|value (c::cs) a| = |(U-J) * value (c::cs) a| := by
        rw [abs_mul, abs_of_pos (sub_pos.mpr sep)]
      _ = |X+Y| := by rw [split]
      _ ≤ |X| + |Y| := abs_add_le _ _
      _ ≤ envelope J U (c::cs) * lower U a 0 +
          envelope J U (c::cs) * upper J a 0 := add_le_add l u
      _ = (U-J)*(envelope J U (c::cs) * a 0) := by
        unfold lower upper
        ring

/-- If the bracket collapses, successive conditional substitutions give
    exactly the power recurrence needed for the degenerate case. -/
theorem pinned (J : ℝ) (cs : List ℝ) (a : Seq)
    (mass : 0 ≤ a 0) (step : ∀ i, i < cs.length → a (i+1) = J * a i) :
    |value cs a| = envelope J J cs * a 0 := by
  induction cs with
  | nil => simp [value, envelope, abs_of_nonneg mass]
  | cons c cs ih =>
    have h : value cs (factor c a) = (1-c*J) * value cs a := by
      have aux (ds : List ℝ) (b d : Seq) (x : ℝ)
          (eq : ∀ i, i ≤ ds.length → b i = x * d i) :
          value ds b = x * value ds d := by
        induction ds generalizing b d with
        | nil => exact eq 0 (by simp)
        | cons t ts rec =>
          apply rec (factor t b) (factor t d)
          intro i hi
          unfold factor
          rw [eq i (by simp; omega), eq (i+1) (by simp; omega)]
          ring
      apply aux
      intro i hi
      unfold factor
      rw [step i (by simp; omega)]
      ring
    rw [value, h, abs_mul, ih (by intro i hi; exact step i (by simp; omega)),
      envelope, max_self, mul_assoc]

/-- Two distinct extensions of a shared prefix cannot both repeat with
    short displacements. -/
theorem competing {α : Type} (x y : ℕ → α) (p a b : ℕ)
    (ha : 0 < a) (hb : 0 < b) (short : a + b ≤ p)
    (agree : ∀ i, i < p → x i = y i)
    (px : ∀ j, j+a ≤ p → x (j+a) = x j)
    (py : ∀ j, j+b ≤ p → y (j+b) = y j) :
    x p = y p := by
  have xa := px (p-a) (by omega)
  have yb := py (p-b) (by omega)
  have xc := px (p-a-b) (by omega)
  have yc := py (p-a-b) (by omega)
  rw [show p-a+a = p by omega] at xa
  rw [show p-b+b = p by omega] at yb
  rw [show p-a-b+a = p-b by omega] at xc
  rw [show p-a-b+b = p-a by omega] at yc
  exact xa.trans ((agree (p-a) (by omega)).trans (yc.trans
    ((agree (p-a-b) (by omega)).symm.trans (xc.symm.trans
      ((agree (p-b) (by omega)).trans yb.symm)))))

end

#print axioms split
#print axioms product_bound
#print axioms pinned
#print axioms competing
end RealizeRead
