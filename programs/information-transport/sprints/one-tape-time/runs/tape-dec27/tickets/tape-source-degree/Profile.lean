import Travel
import Mathlib.Tactic.Positivity
import Mathlib.Data.Rat.Cast.Order
import Mathlib.Tactic.FieldSimp

/-!
A dyadic concave lower envelope for the number of freely prescribable
positions. Rational interpolation also handles odd and unbalanced splits.
-/
namespace DegreeRows

def curve : ℕ → ℕ → ℚ → ℚ
  | 0, _, x => x
  | _+1, 0, x => min x 1
  | d+1, k+1, x => curve d (k+1) (x/2) + curve d k (x/2)

theorem initial (d k : ℕ) {x : ℚ} (small : 0 ≤ x) (bound : x ≤ 1) :
    curve d k x = x := by
  induction d generalizing k x with
  | zero => rfl
  | succ d ih =>
    cases k with
    | zero => exact min_eq_left bound
    | succ k =>
      rw [curve,ih (k+1) (by linarith) (by linarith),ih k (by linarith) (by linarith)]
      ring

theorem stable (d k : ℕ) {x : ℚ} (size : x ≤ 2^d) :
    curve (d+1) k x = curve d k x := by
  induction d generalizing k x with
  | zero =>
    cases k with
    | zero => exact min_eq_left (by simpa using size)
    | succ k => simp only [curve]; ring
  | succ d ih =>
    cases k with
    | zero => rfl
    | succ k =>
      rw [pow_succ] at size
      have half : x/2 ≤ 2^d := by linarith
      rw [curve,ih _ half,ih _ half,curve]

theorem knot {d m : ℕ} (k : ℕ) (fit : m ≤ d) :
    curve d k (2^m) = dim m k := by
  have base (j : ℕ) : curve j k (2^j) = dim j k := by
    induction j generalizing k with
    | zero => simp [curve,monomialZero]
    | succ j ih =>
      cases k with
      | zero =>
        rw [curve,onlyStart,Nat.cast_one,min_eq_right]
        exact one_le_pow₀ (by norm_num)
      | succ k =>
        rw [curve,pow_succ,mul_div_cancel_right₀ _ (by norm_num : (2:ℚ) ≠ 0),ih,ih,pascal,
          Nat.cast_add]
  induction d, fit using Nat.le_induction with
  | base => exact base m
  | succ d h ih => rwa [stable d k (pow_le_pow_right₀ (by norm_num) h)]

theorem chord (d k : ℕ) (x y u v : ℚ) (hu : 0 ≤ u) (hv : 0 ≤ v) (mix : u+v=1) :
    u * curve d k x + v * curve d k y ≤ curve d k (u*x+v*y) := by
  induction d generalizing k x y with
  | zero => exact le_rfl
  | succ d ih =>
    cases k with
    | zero =>
      simp only [curve]
      refine le_min (add_le_add (mul_le_mul_of_nonneg_left (min_le_left _ _) hu)
        (mul_le_mul_of_nonneg_left (min_le_left _ _) hv)) ?_
      linarith only [mul_le_mul_of_nonneg_left (min_le_right x 1) hu,
        mul_le_mul_of_nonneg_left (min_le_right y 1) hv,mix]
    | succ k =>
      rw [curve,curve,curve,show (u*x+v*y)/2 = u*(x/2)+v*(y/2) by ring]
      linarith only [ih (k+1) (x/2) (y/2),ih k (x/2) (y/2)]

theorem splitRank (d k : ℕ) {a b : ℚ} (hb : 0 ≤ b) (ord : b ≤ a) (hi : a ≤ 2^d) :
    curve (d+1) (k+1) (a+b) ≤ curve d (k+1) a + curve d k b := by
  by_cases nz : a+b = 0
  · have za : a = 0 := by linarith
    have zb : b = 0 := by linarith
    simp only [nz,za,zb,initial (x := 0) _ _ le_rfl zero_le_one,add_zero,le_refl]
  have pq : 0 < a+b := lt_of_le_of_ne (by linarith) (Ne.symm nz)
  let u := (a-b)/(a+b)
  let v := 2*b/(a+b)
  have hu : 0 ≤ u := div_nonneg (by linarith) pq.le
  have hv : 0 ≤ v := div_nonneg (by linarith) pq.le
  have mix : u+v=1 := by unfold u v; field_simp; ring
  have l := chord (d+1) (k+1) (a+b) ((a+b)/2) u v hu hv mix
  have r := chord (d+1) k 0 ((a+b)/2) u v hu hv mix
  have hl : u*(a+b)+v*((a+b)/2) = a := by unfold u v; field_simp
  have hr : u*0+v*((a+b)/2) = b := by unfold u v; field_simp
  have half : (a+b)/2 ≤ 2^d := by linarith
  rw [hl,stable d _ hi,stable d _ half] at l
  rw [hr,stable d _ (ord.trans hi),stable d _ half,initial _ _ le_rfl zero_le_one] at r
  have id := congrArg (fun z => z * curve (d+1) (k+1) (a+b)) mix
  rw [curve] at l id ⊢
  linarith only [l,r,id]

theorem fromRank {d k m q r : ℕ} (depth : m ≤ d) (cap : q ≤ 2^m)
    (rank : curve d k q ≤ r) : dim m k * q ≤ 2^m * r := by
  let u : ℚ := (q:ℚ) / (2:ℚ)^m
  have hu : 0 ≤ u := div_nonneg (Nat.cast_nonneg _) (by positivity)
  have hv : 0 ≤ 1-u := by
    apply sub_nonneg.mpr
    unfold u
    rw [div_le_iff₀ (by positivity),one_mul]
    exact_mod_cast cap
  have h := chord d k (2^m) 0 u (1-u) hu hv (by ring)
  rw [knot k depth,initial _ _ le_rfl zero_le_one,mul_zero,add_zero,add_zero] at h
  unfold u at h
  rw [div_mul_cancel₀ _ (by positivity)] at h
  have g := h.trans rank
  rw [div_mul_eq_mul_div,div_le_iff₀ (by positivity),mul_comm (q:ℚ),mul_comm (r:ℚ)] at g
  exact_mod_cast g

end DegreeRows
#print axioms DegreeRows.stable
#print axioms DegreeRows.knot
#print axioms DegreeRows.chord
#print axioms DegreeRows.splitRank
#print axioms DegreeRows.fromRank
