import Mathlib.Data.ZMod.Basic
import Mathlib.Data.Nat.Choose.Basic

/- The eight rounded rows rule out total order 3m when the
   winding orders are restricted. Work after dividing orders by h. -/
namespace RoundedTest

abbrev F := ZMod 2
def C (x i : ℕ) : F := (x.choose i : F)

lemma twice (a : F) : a + a = 0 := by
  rw [← two_mul, show (2:F) = 0 by decide, zero_mul]

lemma cancel (a b c : F) : a+c = (a+b)+(b+c) := by
  rw [← add_assoc, add_assoc a b b, twice, add_zero]

lemma difference (p x k : ℕ) :
    C (x+2^p) k + C x k = if 2^p ≤ k then C x (k-2^p) else 0 := by
  induction p generalizing x k with
  | zero =>
    cases k with
    | zero => simpa [C] using (twice 1)
    | succ k =>
      unfold C
      rw [pow_zero, if_pos (by omega), Nat.add_sub_cancel, ← Nat.succ_eq_add_one x,
          ← Nat.succ_eq_add_one k, Nat.choose_succ_succ, Nat.cast_add, add_assoc,
          twice, add_zero]
  | succ p ih =>
    rw [pow_succ, Nat.mul_two, ← Nat.add_assoc, cancel _ (C (x+2^p) k), ih, ih]
    by_cases lo : 2^p ≤ k
    · simp only [lo, if_true, ih, show (2^p ≤ k-2^p) = (2^p+2^p ≤ k) by
        apply propext; omega, Nat.sub_sub]
    · simp [lo, show ¬ 2^p + 2^p ≤ k by omega]

lemma unchanged (p x k : ℕ) (h : k < 2^p) : C (x+2^p) k = C x k := by
  have z := difference p x k
  rw [if_neg (by omega)] at z
  exact add_right_cancel (z.trans (twice _).symm)

lemma twice_step (p x k : ℕ) (h : k ≤ 2^p) : C (x+2*2^p) k = C x k := by
  rw [show 2*2^p = 2^(p+1) by rw [pow_succ, Nat.mul_comm]]
  apply unchanged
  rw [pow_succ]
  have := Nat.two_pow_pos p
  omega

lemma group (a b c d : F) : a+b+c+d = (a+c)+(b+d) := by
  rw [add_right_comm a b c, add_assoc (a+c)]

theorem balance (p i j l : ℕ) (h : i+j+l ≤ 2^p) :
    let m := 2^p
    C 0 i * C (3*m-1) j * C m l +
    C (m-1) i * C m j * C (3*m-1) l +
    C m i * C (m-1) j * C (3*m) l +
    C (2*m-1) i * C m j * C (3*m-1) l = 0 := by
  dsimp only
  have pos : 0 < 2^p := Nat.two_pow_pos _
  have e : 2*2^p-1 = (2^p-1)+2^p := by omega
  by_cases hi : i < 2^p
  · have u := unchanged p 0 i hi
    rw [Nat.zero_add] at u
    have v := twice_step p (2^p-1) j (by omega)
    rw [show 2^p-1+2*2^p=3*2^p-1 by omega] at v
    rw [u, e, unchanged _ _ _ hi, v, show 3*2^p=2^p+2*2^p by omega,
        twice_step _ _ _ (by omega)]
    rw [group, twice, twice, add_zero]
  · have u := difference p 0 i
    have v := difference p (2^p-1) i
    rw [if_pos (by omega), Nat.zero_add, show i-2^p=0 by omega] at u
    rw [if_pos (by omega), show i-2^p=0 by omega] at v
    have cz (x : ℕ) : C x 0 = 1 := by simp [C]
    rw [cz] at u v
    simp only [show j=0 by omega, show l=0 by omega, cz, mul_one, e]
    rw [group, add_comm (C 0 _), u, add_comm (C (2^p-1) _), v, twice]

def pair (m i j k x y z : ℕ) : F :=
  C x i * C y j * (C (z+2*m) k + C z k)

theorem eight (p i j k : ℕ) (h : i+j+k ≤ 3*2^p) :
    let m := 2^p
    pair m i j k 0 (3*m-1) m +
    pair m i j k (m-1) m (3*m-1) +
    pair m i j k m (m-1) (3*m) +
    pair m i j k (2*m-1) m (3*m-1) = 0 := by
  have diff (z : ℕ) : C (z+2*2^p) k + C z k =
      if 2*2^p ≤ k then C z (k-2*2^p) else 0 := by
    rw [show 2*2^p = 2^(p+1) by rw [pow_succ, Nat.mul_comm]]
    exact difference _ _ _
  dsimp only
  by_cases e : 2*2^p ≤ k
  · simp only [pair, diff, if_pos e]
    exact balance p _ _ _ (by omega)
  · simp [pair, diff, e]

lemma bounds {h : ℕ} (hp : 0 < h) (x : ℕ) :
    (x/h)*h ≤ x ∧ x < (x/h)*h+h := by
  refine ⟨Nat.div_mul_le_self x h, ?_⟩
  rw [← Nat.succ_mul, ← Nat.div_lt_iff_lt_mul hp]
  exact Nat.lt_succ_self _

/-- Negative counts permit the inclusive population endpoint.
    x is the number of negative votes for the winning side's bit. -/
theorem inclusive {h x y r N : ℕ} (hp : 0 < h) (population : x+y+1 ≤ N*h)
    (side : r ≤ x) (margin : x+y ≤ 3*r+1) :
    x/h + y/h < N ∧ r/h ≤ x/h ∧ x/h + y/h ≤ 3*(r/h)+2 ∧ y/h ≤ 2*(x/h)+1 := by
  obtain ⟨xl,xu⟩ := bounds hp x
  obtain ⟨yl,_⟩ := bounds hp y
  obtain ⟨_,ru⟩ := bounds hp r
  refine ⟨?_, Nat.div_le_div_right side, ?_, ?_⟩
  · by_contra! e
    have := Nat.mul_le_mul_right h e
    rw [Nat.add_mul] at this
    omega
  · by_contra! e
    have := Nat.mul_le_mul_right h (show 3*(r/h)+3 ≤ x/h+y/h by omega)
    rw [Nat.add_mul, Nat.add_mul, Nat.mul_assoc] at this
    omega
  · by_contra! e
    have := Nat.mul_le_mul_right h (show 2*(x/h)+2 ≤ y/h by omega)
    rw [Nat.add_mul, Nat.mul_assoc] at this
    omega

#print axioms inclusive
#print axioms difference
#print axioms balance
#print axioms eight
end RoundedTest
