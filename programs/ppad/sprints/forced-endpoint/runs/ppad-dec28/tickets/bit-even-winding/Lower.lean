import Rounded
import Mathlib.Data.Nat.Choose.Lucas

/- Lift the scaled eight-row test to the original orders and both populations.
   The first two Lucas steps follow the earlier Cover and Parity files. -/
namespace RawWinding

open RoundedTest

abbrev Rule := ℕ → ℕ → ℕ → F

def col (i j l : ℕ) : Rule := fun b f w => C b i * C f j * C w l

def two (m h : ℕ) (g : Rule) (b f w r : ℕ) : F :=
  g (b*h) (f*h) ((w+2*m)*h+r) + g (b*h) (f*h) (w*h+(h-1))

def test (m h : ℕ) (g : Rule) : F :=
  two m h g 0 (3*m-1) m 0 +
  two m h g (m-1) m (3*m-1) 0 +
  two m h g m (m-1) (3*m) 0 +
  two m h g (2*m-1) m (3*m-1) (h-1)

lemma count (n i : ℕ) :
    C (n*2) i = if i%2=0 then C n (i/2) else 0 := by
  have e := Choose.choose_modEq_choose_mod_mul_choose_div_nat (n := n*2) (k := i) (p := 2)
  unfold C
  rw [(ZMod.natCast_eq_natCast_iff _ _ _).mpr e, Nat.cast_mul,
      Nat.mul_mod_left, Nat.mul_div_cancel _ (by decide : 0 < 2)]
  by_cases u : i%2 = 0
  · simp [u]
  · simp [show i%2=1 by omega]

lemma winding (w k : ℕ) : C w (k*2) = C (w/2) k := by
  have e := Choose.choose_modEq_choose_mod_mul_choose_div_nat (n := w) (k := k*2) (p := 2)
  unfold C
  rw [(ZMod.natCast_eq_natCast_iff _ _ _).mpr e,
      Nat.mul_mod_left, Nat.mul_div_cancel _ (by decide : 0 < 2)]
  simp

lemma drop (m h i j k b f w r : ℕ) (hp : h > 0) (ei : i%2=0) (ej : j%2=0) :
    two m (h*2) (col i j (k*2)) b f w r =
    two m h (col (i/2) (j/2) k) b f w (r/2) := by
  simp only [two, col, ← Nat.mul_assoc, count, ei, ej, if_true, winding]
  rw [show (w*h*2 + (h*2-1))/2 = w*h+(h-1) by omega,
      show ((w+2*m)*h*2+r)/2 = (w+2*m)*h+r/2 by omega]

theorem kill (p t i j k : ℕ) (low : i+j+k*2^t < (3*2^p+1)*2^t) :
    test (2^p) (2^t) (col i j (k*2^t)) = 0 := by
  induction t generalizing i j with
  | zero =>
    rw [pow_zero, Nat.mul_one, Nat.mul_one] at low
    have e := RoundedTest.eight p i j k (by omega)
    simpa only [test, two, col, pair, pow_zero, Nat.mul_one, Nat.sub_self, Nat.add_zero,
      mul_add] using e
  | succ t ih =>
    rw [pow_succ, ← Nat.mul_assoc, ← Nat.mul_assoc] at low
    rw [pow_succ, ← Nat.mul_assoc]
    have hp : 0 < 2^t := Nat.two_pow_pos _
    by_cases ei : i%2 = 0
    · by_cases ej : j%2 = 0
      · simp only [test, drop _ _ _ _ _ _ _ _ _ hp ei ej,
          show (2^t*2-1)/2 = 2^t-1 by omega, Nat.zero_div]
        exact ih _ _ (by omega)
      · simp only [test, two, col, ← Nat.mul_assoc, count, ej, if_false,
          mul_zero, zero_mul, zero_add]
    · have cz : C 0 i = 0 := by simpa [ei] using count 0 i
      simp only [test, two, col, ← Nat.mul_assoc, count, ei, if_false, cz,
        zero_mul, zero_add]

/-- Arbitrary binary coefficients are represented by retaining a finite list
    of terms, with repeated occurrences summing modulo two. -/
abbrev Term := ℕ × ℕ × ℕ

def value (h : ℕ) : List Term → Rule
  | [] => fun _ _ _ => 0
  | (i,j,k) :: tail => fun b f w => col i j (k*h) b f w + value h tail b f w

lemma linear (m h : ℕ) (g g' : Rule) :
    test m h (fun b f w => g b f w + g' b f w) = test m h g + test m h g' := by
  simp only [test, two]
  ac_rfl

theorem cancel (p t : ℕ) (L : List Term)
    (low : ∀ z ∈ L, z.1+z.2.1+z.2.2*2^t < (3*2^p+1)*2^t) :
    test (2^p) (2^t) (value (2^t) L) = 0 := by
  induction L with
  | nil => simp [test, two, value]
  | cons t' L ih =>
    obtain ⟨i,j,k⟩ := t'
    rw [value, linear, kill p t i j k (low _ (List.mem_cons_self ..)),
      ih (fun z hz => low z (List.mem_cons_of_mem _ hz)), zero_add]

/-- Promise with one right negative. W is D-1+4q. -/
def Works (q n : ℕ) (g : Rule) : Prop :=
  ∀ B F W, 1 ≤ F → B+F < n → 4*q ≤ W+F+1 → W ≤ B+4*q →
    (B+F+12*q ≤ 3*W+1 ∨ B+F+3*W+2 ≤ 12*q) →
    g B F W = if 4*q ≤ W then 1 else 0

set_option maxHeartbeats 1000000

theorem forced {m h n : ℕ} (hm : 2 ≤ m) (hh : 2 ≤ h)
    (pop : 3*(m*h)-h+1 ≤ n) (g : Rule) (ok : Works (m*h) n g) :
    test m h g = 1 := by
  have lo : 2*h ≤ m*h := Nat.mul_le_mul_right h hm
  simp only [test, two, Nat.add_mul, Nat.sub_mul, Nat.one_mul, Nat.zero_mul,
    Nat.mul_assoc, Nat.add_zero]
  repeat' first
    | rw [ok _ _ _ (by omega) (by omega) (by omega) (by omega) (by omega)]
    | rw [if_pos (by omega)]
    | rw [if_neg (by omega)]
  decide

theorem obstruction (p t n : ℕ) (hm : 2 ≤ 2^p) (hh : 2 ≤ 2^t)
    (pop : 3*(2^p*2^t)-2^t+1 ≤ n) (L : List Term)
    (low : ∀ z ∈ L, z.1+z.2.1+z.2.2*2^t < (3*2^p+1)*2^t) :
    ¬Works (2^p*2^t) n (value (2^t) L) := by
  intro ok
  have a := forced hm hh pop _ ok
  rw [cancel _ _ _ low] at a
  exact zero_ne_one a

/-- The terminal population has its own shorter even formula. -/
theorem terminal {B F W q : ℕ}
    (cap : B+F+1=3*q) (lo : 4*q ≤ W+F+1) (hi : W ≤ B+4*q)
    (gap : B+F+12*q ≤ 3*W+1 ∨ B+F+3*W+2 ≤ 12*q) :
    ((B/(2*q))%2 + (B/q%2)*(W/q%2))%2 = if 4*q ≤ W then 1 else 0 := by
  by_cases small : B < q
  · rw [Nat.div_eq_of_lt small, Nat.div_eq_of_lt (show B < 2*q by omega),
        if_neg (by omega)]
    simp
  by_cases large : 2*q ≤ B
  · have v : B/q = 2 := Nat.div_eq_of_lt_le large (by omega)
    have u : B/(2*q) = 1 := Nat.div_eq_of_lt_le (by omega) (by omega)
    rw [u, v, if_pos (by omega)]
    simp
  have u : B/q = 1 := Nat.div_eq_of_lt_le (by omega) (by omega)
  rw [u, Nat.div_eq_of_lt (show B < 2*q by omega)]
  split
  · have v : W/q = 5 := Nat.div_eq_of_lt_le (by omega) (by omega)
    rw [v]
  · have v : W/q = 2 := Nat.div_eq_of_lt_le (by omega) (by omega)
    rw [v]

theorem rectangle (p i j l : ℕ) (low : i+j+l < 2*2^p) :
    let q := 2^p
    col i j l 0 (3*q-1) q + col i j l 0 (3*q-1) (2*q) +
    (col i j l q (2*q-1) (5*q) + col i j l q (2*q-1) (2*q)) = 0 := by
  dsimp only [col]
  have pos := Nat.two_pow_pos p
  have u : C (5*2^p) l = C (2^p) l := by
    rw [show 5*2^p = 2^p + 2^(p+2) by rw [pow_add]; omega]
    exact unchanged _ _ _ (by rw [pow_add]; omega)
  rw [u]
  by_cases el : l < 2^p
  · have v : C (2*2^p) l = C (2^p) l := by
      rw [Nat.two_mul]
      exact unchanged _ _ _ el
    rw [v, twice, twice, zero_add]
  · have v := unchanged p 0 i (by omega)
    rw [Nat.zero_add] at v
    have d := unchanged p (2*2^p-1) j (by omega)
    rw [show 2*2^p-1+2^p = 3*2^p-1 by omega] at d
    rw [v, d, twice]

#print axioms terminal
#print axioms rectangle

#print axioms kill
#print axioms cancel
#print axioms forced
#print axioms obstruction
end RawWinding
