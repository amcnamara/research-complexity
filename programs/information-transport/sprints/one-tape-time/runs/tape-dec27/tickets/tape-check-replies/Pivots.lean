import Mathlib.Data.Real.Sqrt
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

/- A constructive minor of the matrix of dyadic lags crossing a cut.
The list gives the row and column of each pivot in their new order.
No field operations are required to exhibit the zero pattern. -/
namespace ReplyReview
open Finset
abbrev Entry := ℕ × ℕ

def hit (A : ℕ → Bool) (r c : ℕ) : Prop :=
  A r ≠ A c ∧ ∃ j : ℕ, r = c + 2^j

def minor (A : ℕ → Bool) (l n : ℕ) (xs : List Entry) : Prop :=
  (∀ e ∈ xs, l ≤ e.1 ∧ e.1 < l+n ∧ l ≤ e.2 ∧ e.2 < l+n ∧ hit A e.1 e.2) ∧
  xs.Pairwise (fun e f => ¬ hit A e.1 f.2)

variable {A : ℕ → Bool} {l k : ℕ}

theorem glue {xs ys : List Entry} (a : minor A l k xs)
    (b : minor A (l+k) k ys) : minor A l (k+k) (xs ++ ys) := by
  refine ⟨?_, List.pairwise_append.mpr ⟨a.2, b.2, ?_⟩⟩
  · intro e he
    rcases List.mem_append.mp he with h|h
    · rcases a.1 e h with ⟨h1,h2,h3,h4,h5⟩
      exact ⟨h1,by omega,h3,by omega,h5⟩
    · rcases b.1 e h with ⟨h1,h2,h3,h4,h5⟩
      exact ⟨by omega,by omega,by omega,by omega,h5⟩
  · rintro e he f hf ⟨_,j,eq⟩
    have lt := (a.1 e he).2.1
    have lo := (b.1 f hf).2.2.1
    exact (not_lt_of_ge (lo.trans (Nat.le_add_right f.2 (2^j)))) (eq ▸ lt)

theorem gap (p r c : ℕ) (lo : c + 2^p < r) (hi : r < c + 2^p + 2^p) :
    ¬hit A r c := by
  rintro ⟨_,j,eq⟩
  rcases le_or_gt j p with h|h
  · have s := Nat.pow_le_pow_right (by decide : 2 > 0) h
    omega
  · have s := Nat.pow_le_pow_right (by decide : 2 > 0) (show p+1 ≤ j from h)
    rw [pow_succ] at s
    omega

def mass (A : ℕ → Bool) (l t : ℕ) : ℝ :=
  ∑ j ∈ range t, if A (l+j) then (1:ℝ) else 0

/-- Use opposite-half pairs in decreasing order of their offsets. -/
theorem across (A : ℕ → Bool) (l p t : ℕ) (lim : t ≤ 2^p) :
    ∃ xs, minor A l (2^p+2^p) xs ∧ (∀ e ∈ xs, e.2 < l+t) ∧
    |mass A l t - mass A (l+2^p) t| ≤ (xs.length:ℝ) := by
  induction t with
  | zero => exact ⟨[],by simp [minor],by simp,by simp [mass]⟩
  | succ t ih =>
    obtain ⟨xs,ok,before,score⟩ := ih (by omega)
    have advance (b : ℕ) : mass A b (t+1) = mass A b t +
        (if A (b+t) then (1:ℝ) else 0) := sum_range_succ _ _
    by_cases same : A (l+2^p+t) = A (l+t)
    · refine ⟨xs,ok,fun e he => lt_trans (before e he) (by omega),?_⟩
      rw [advance,advance,same,add_sub_add_right_eq_sub]
      exact score
    · let a : Entry := (l+2^p+t,l+t)
      have diag : hit A a.1 a.2 := ⟨same,p,by dsimp [a]; omega⟩
      refine ⟨a::xs, ⟨?_,List.pairwise_cons.mpr ⟨?_,ok.2⟩⟩,?_,?_⟩
      · intro e he
        rcases List.mem_cons.mp he with rfl|h
        · refine ⟨?_,?_,?_,?_,diag⟩ <;> dsimp [a] <;> omega
        · exact ok.1 e h
      · intro e he
        have old := before e he
        have low := (ok.1 e he).2.2.1
        apply gap p <;> dsimp [a] <;> omega
      · intro e he
        rcases List.mem_cons.mp he with rfl|h
        · dsimp [a]; omega
        · have := before e h
          omega
      · rw [advance,advance,List.length_cons,Nat.cast_add,Nat.cast_one]
        rw [abs_le] at score ⊢
        split <;> split <;> constructor <;> linarith

noncomputable def density (A : ℕ → Bool) (l p : ℕ) : ℝ := mass A l (2^p) / 2^p
def variance (u : ℝ) := u * (1-u)
noncomputable def price (p : ℕ) (z : ℝ) := 1/4 + p*z^2

theorem halve (A : ℕ → Bool) (l p : ℕ) :
    density A l (p+1) = (density A l p + density A (l+2^p) p)/2 := by
  unfold density mass
  rw [show (2:ℕ)^(p+1) = 2^p + 2^p by rw [pow_succ]; omega, sum_range_add, pow_succ]
  simp only [← Nat.add_assoc]
  ring

/-- A free threshold z. Large local minors pay for a whole variance.
Otherwise the square of the difference of the child densities is cheap. -/
theorem merge (p : ℕ) (z a b r s t : ℝ) (hz : 0 ≤ z)
    (hl : z * variance a ≤ price p z * s)
    (hr : z * variance b ≤ price p z * t)
    (children : (s+t)/2 ≤ r) (diff : |(a-b)/2| ≤ r) :
    z * variance ((a+b)/2) ≤ price (p+1) z * r := by
  have pp : 0 ≤ price p z := by unfold price; positivity
  have pr := (abs_nonneg _).trans diff
  have step : price (p+1) z = price p z + z^2 := by
    unfold price
    push_cast
    ring
  rw [step]
  rcases le_total z r with big | small
  · have cap : variance ((a+b)/2) ≤ 1/4 := by
      unfold variance
      nlinarith [sq_nonneg ((a+b)/2 - 1/2)]
    have more : (1:ℝ)/4 ≤ price p z + z^2 := by
      unfold price
      have pn : 0 ≤ (p:ℝ)*z^2 := by positivity
      linarith [sq_nonneg z]
    linarith only [mul_le_mul_of_nonneg_left cap hz, big,
      mul_le_mul_of_nonneg_right more pr]
  · have close : ((a-b)/2)^2 ≤ r*z := by
      rw [← sq_abs, sq]
      exact mul_le_mul diff (diff.trans small) (abs_nonneg _) pr
    unfold variance at hl hr ⊢
    linarith only [hl,hr,mul_le_mul_of_nonneg_left children pp,
      mul_le_mul_of_nonneg_left close hz]

theorem build (A : ℕ → Bool) (p l : ℕ) (z : ℝ) (hz : 0 ≤ z) :
    ∃ xs, minor A l (2^p) xs ∧
      z * variance (density A l p) ≤ price p z * ((xs.length:ℝ) / 2^p) := by
  induction p generalizing l with
  | zero =>
    refine ⟨[],by simp [minor],?_⟩
    have d0 : density A l 0 = if A l then 1 else 0 := by
      unfold density mass
      rw [pow_zero, sum_range_one, pow_zero, div_one, Nat.add_zero]
    cases h : A l <;> simp [variance, d0, h]
  | succ p ih =>
    obtain ⟨xs,sx,bx⟩ := ih l
    obtain ⟨ys,sy,by'⟩ := ih (l+2^p)
    obtain ⟨us,su,_,bu⟩ := across A l p (2^p) le_rfl
    obtain ⟨vs,good,both,other⟩ :
        ∃ vs, minor A l (2^p+2^p) vs ∧
        xs.length + ys.length ≤ vs.length ∧ us.length ≤ vs.length := by
      rcases le_total (xs.length + ys.length) us.length with h|h
      · exact ⟨us,su,h,le_rfl⟩
      · exact ⟨xs++ys,glue sx sy,by simp,by simpa using h⟩
    have width : (2:ℕ)^(p+1) = 2^p + 2^p := by rw [pow_succ]; omega
    refine ⟨vs,by rw [width]; exact good,?_⟩
    rw [halve]
    refine merge _ _ _ _ _ _ _ hz bx by' ?_ ?_
    · rw [← add_div, div_div, pow_succ]
      have bound : (xs.length:ℝ) + ys.length ≤ vs.length := by exact_mod_cast both
      exact (div_le_div_iff_of_pos_right (by positivity)).mpr bound
    · unfold density
      rw [← sub_div, div_div, abs_div, abs_of_pos (by positivity : (0:ℝ) < 2^p*2),
          pow_succ]
      have bound : |mass A l (2^p) - mass A (l+2^p) (2^p)| ≤ (vs.length:ℝ) :=
        bu.trans (by exact_mod_cast other)
      exact (div_le_div_iff_of_pos_right (by positivity)).mpr bound

/-- The chosen triangular submatrix has size at least
    2^p times the variance of the cut divided by sqrt p. -/
theorem triangular (A : ℕ → Bool) (p l : ℕ) (hp : 0 < p) :
    ∃ xs, minor A l (2^p) xs ∧
      variance (density A l p) ≤ Real.sqrt p * ((xs.length:ℝ) / 2^p) := by
  have pos : 0 < Real.sqrt p := by positivity
  have sqr := Real.sq_sqrt (show (0:ℝ) ≤ p by positivity)
  obtain ⟨xs,hx,b⟩ := build A p l (1 / (2*Real.sqrt p)) (by positivity)
  have pr : price p (1 / (2*Real.sqrt p)) = 1/2 := by
    unfold price
    field_simp
    linarith
  rw [pr] at b
  refine ⟨xs,hx,?_⟩
  have h := (div_le_iff₀ (by positivity : 0 < 2*Real.sqrt p)).mp
    (show variance (density A l p) / (2*Real.sqrt p) ≤ (1/2) * ((xs.length:ℝ) / 2^p) by
      rw [div_mul_eq_mul_div, one_mul] at b
      exact b)
  linarith

end ReplyReview
#print axioms ReplyReview.across
#print axioms ReplyReview.triangular
