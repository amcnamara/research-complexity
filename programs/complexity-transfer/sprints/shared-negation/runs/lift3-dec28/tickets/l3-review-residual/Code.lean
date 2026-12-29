import Mathlib.Data.Nat.Basic

/-! Independent verification of the integer code, including every carry.
    The exponents run from the low end of the word. -/
namespace ResidualReview

def floorAt (b x : ℕ) := x / 2^b * 2^b

def term (D n x : ℕ) := 2^n / D * (x / 2^n)

def extra (D x : ℕ) : ℕ → ℕ
  | 0 => 0
  | n+1 => extra D x n + term D n x

def code (D h x : ℕ) := x + extra D x h

private theorem below (b x y : ℕ) (div : 2^b ∣ y) (le : y ≤ x) :
    y ≤ floorAt b x := by
  calc
    y = y / 2^b * 2^b := (Nat.div_mul_cancel div).symm
    _ ≤ _ := Nat.mul_le_mul_right _ (Nat.div_le_div_right le)

private theorem remainder (b x : ℕ) : floorAt b x + x % 2^b = x := by
  unfold floorAt
  rw [Nat.mul_comm, Nat.div_add_mod]

private theorem nested (b n x : ℕ) :
    floorAt n x ≤ floorAt n (floorAt b x) + x % 2^b := by
  rcases Nat.le_total n b with h | h
  · have div : 2^n ∣ floorAt b x :=
      Nat.dvd_trans (Nat.pow_dvd_pow 2 h) (Nat.dvd_mul_left _ _)
    have eq : floorAt n (floorAt b x) = floorAt b x := Nat.div_mul_cancel div
    rw [eq, remainder]
    exact Nat.div_mul_le_self _ _
  · have le : floorAt n x ≤ floorAt b x :=
      below _ _ _ (Nat.dvd_trans (Nat.pow_dvd_pow 2 h) (Nat.dvd_mul_left _ _))
        (Nat.div_mul_le_self _ _)
    exact Nat.le_trans (below _ _ _ (Nat.dvd_mul_left _ _) le) (Nat.le_add_right _ _)

private theorem loss (D b n x : ℕ) :
    D * term D n x ≤ D * term D n (floorAt b x) + x % 2^b := by
  have h := nested b n x
  unfold floorAt at h
  have bound := Nat.mul_le_mul_left (x / 2^n - floorAt b x / 2^n) (Nat.mul_div_le (2^n) D)
  rw [Nat.sub_mul, Nat.sub_mul] at bound
  unfold term
  rw [← Nat.mul_assoc, ← Nat.mul_assoc, Nat.mul_comm (D * _), Nat.mul_comm (D * _)]
  unfold floorAt at *
  omega

private theorem cumulative (D b h x : ℕ) :
    D * extra D x h ≤ D * extra D (floorAt b x) h + h * (x % 2^b) := by
  induction h with
  | zero => simp [extra]
  | succ n ih =>
    simp only [extra, Nat.mul_add, Nat.succ_mul]
    have step := loss D b n x
    omega

/-- Dropping any b low bits loses at most twice their total value. -/
theorem truncate (D b h x : ℕ) (pos : 0 < D) (cover : h ≤ D) :
    code D h x ≤ code D h (floorAt b x) + 2 * (x % 2^b) := by
  have est := cumulative D b h x
  have small := Nat.mul_le_mul_right (x % 2^b) cover
  have aux : extra D x h ≤ extra D (floorAt b x) h + x % 2^b := by
    apply Nat.le_of_mul_le_mul_left _ pos
    rw [Nat.mul_add]
    omega
  unfold code
  have r := remainder b x
  omega

private theorem stepTerm (D n x y : ℕ) (xy : x ≤ y) :
    term D n x ≤ term D n y :=
  Nat.mul_le_mul_left _ (Nat.div_le_div_right xy)

private theorem stepExtra (D h x y : ℕ) (xy : x ≤ y) :
    extra D x h ≤ extra D y h := by
  induction h with
  | zero => exact Nat.le_refl _
  | succ n ih => exact Nat.add_le_add ih (stepTerm D n x y xy)

theorem increasing (D h x y : ℕ) (xy : x < y) : code D h x < code D h y :=
  Nat.add_lt_add_of_lt_of_le xy (stepExtra D h x y (Nat.le_of_lt xy))

/-- At a dyadic boundary the term of that scale alone gives the extra gap. -/
theorem carry (D b h z : ℕ) (inside : b < h) (boundary : 2^b ∣ z+1) :
    code D h z + 1 + 2^b / D ≤ code D h (z+1) := by
  have gap : z / 2^b < (z+1) / 2^b := by
    apply (Nat.div_lt_iff_lt_mul (Nat.two_pow_pos b)).mpr
    rw [Nat.div_mul_cancel boundary]
    exact Nat.lt_succ_self z
  have jump : term D b z + 2^b / D ≤ term D b (z+1) := by
    unfold term
    rw [← Nat.mul_succ]
    exact Nat.mul_le_mul_left _ gap
  suffices extra D z h + 2^b / D ≤ extra D (z+1) h by
    unfold code
    omega
  induction h with
  | zero => omega
  | succ n ih =>
    simp only [extra]
    by_cases atCut : n = b
    · subst n
      have same := stepExtra D b z (z+1) (Nat.le_succ z)
      omega
    · have prev := ih (by omega)
      have same := stepTerm D n z (z+1) (Nat.le_succ z)
      omega

#print axioms truncate
#print axioms increasing
#print axioms carry
end ResidualReview
