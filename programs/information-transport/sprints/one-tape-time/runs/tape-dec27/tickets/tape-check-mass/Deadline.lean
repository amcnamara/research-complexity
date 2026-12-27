import Donor

/-!
Independent check of the inversion for the assigned error and completeness.
Uses the pinned Transport.donorError. The schedule construction is
proved separately in the review. Here m is the circuit threshold.
-/
namespace TimedMask
open Adaptive Transport Finset
open scoped Classical
noncomputable section
variable {N n L m k f H E : ℕ}

theorem forceExponent {mass total ρ : ℝ} (hn : 8 ≤ n) (pos : 0 < total)
    (half : total ≤ 2 * mass) (nn : 0 ≤ ρ) (cap : 2^m * ρ ≤ 1)
    (est : mass * 2^(128*n) ≤ total * (1 + 2^(2+E) * ρ * 2^(128*n))) :
    m ≤ E+4 := by
  by_contra low
  have tiny : 8 * (2:ℝ)^(2+E) ≤ 2^m := by
    calc
      _ = (2:ℝ)^(3+(2+E)) := by norm_num [pow_add, mul_assoc]
      _ ≤ (2:ℝ)^m := pow_le_pow_right₀ (by norm_num) (show 3+(2+E) ≤ m by omega)
  have err : 8 * ((2:ℝ)^(2+E) * ρ) ≤ 1 := by
    rw [← mul_assoc]
    exact (mul_le_mul_of_nonneg_right tiny nn).trans cap
  have large : (8:ℝ) ≤ 2^(128*n) := by
    calc
      _ = (2:ℝ)^3 := by norm_num
      _ ≤ (2:ℝ)^(128*n) := pow_le_pow_right₀ (by norm_num) (show 3 ≤ 128*n by omega)
  have p : (0:ℝ) < 2^(128*n) := by positivity
  linarith only [est, pos, mul_le_mul_of_nonneg_right half p.le,
    mul_le_mul_of_nonneg_left large pos.le,
    mul_le_mul_of_nonneg_right err (mul_pos pos p).le]

theorem squareScale (np : 0 < N) (hn : 0 < n) (kp : 0 < k) :
    scale N n L k ^ 2 * N ≤ 4 * n * (L+N) * k := by
  let v := n * (L+N) * k / N
  have vp : 1 ≤ v := by
    apply (Nat.le_div_iff_mul_le np).mpr
    rw [one_mul]
    exact (Nat.le_add_left _ _).trans ((Nat.le_mul_of_pos_left _ hn).trans
      (Nat.le_mul_of_pos_right _ kp))
  have sd : (v.sqrt + 1)^2 ≤ 4*v := by
    linarith only [Nat.sqrt_le v, vp, Nat.sqrt_le_self v]
  change (v.sqrt + 1)^2 * N ≤ _
  have div : v*N ≤ n*(L+N)*k := Nat.div_mul_le_self _ _
  linarith only [Nat.mul_le_mul_right N sd, div]

theorem priceInversion (np : 0 < N) (hn : 0 < n) (kp : 0 < k)
    (size : 8 ≤ m) (catalog : H+k ≤ 4*m*f) (cost : m ≤ E+4)
    (rate : E*k ≤ 83*scale N n L k*(H+k)) :
    N*k ≤ 2^22 * n * (L+N) * f^2 := by
  let e := scale N n L k
  have half : m ≤ 2*E := by omega
  have part : k ≤ 1024*e*f := by
    apply Nat.le_of_mul_le_mul_left _ (show 0 < m by omega)
    have prod : 0 ≤ m*e*f := Nat.zero_le _
    change E*k ≤ 83*e*(H+k) at rate
    linarith only [rate, Nat.mul_le_mul_left (83*e) catalog,
      Nat.mul_le_mul_right k half, prod]
  have square : e^2*N ≤ 4*n*(L+N)*k := squareScale np hn kp
  apply Nat.le_of_mul_le_mul_right _ kp
  linarith only [Nat.mul_le_mul_left N (Nat.mul_self_le_mul_self part),
    Nat.mul_le_mul_right (f^2) square]

theorem unpad (chunkSize : m*f < 4096*n*k)
    (grow : 2^35*n^2*f ≤ m)
    (lower : N*k ≤ 2^22*n*(L+N)*f^2) (np : 0 < N) :
    N*m < 2^35*n^2*f*L := by
  have padded : N*m < 2^34*n^2*(L+N)*f := by
    have mul : N*m*f < 2^34*n^2*(L+N)*f*f := by
      linarith only [Nat.mul_lt_mul_of_pos_left chunkSize np,
        Nat.mul_le_mul_left (4096*n) lower]
    exact Nat.lt_of_mul_lt_mul_right mul
  linarith only [padded, Nat.mul_le_mul_left N grow]

theorem deadlineInversion (hn : 8 ≤ n) (h : Window (2^n) n m)
    (grow : 2^35*n^2*Nat.log 2 m ≤ m)
    (within : 65536*n*L ≤ 2^n*chunk n m →
      ∃ E, m ≤ E+4 ∧ E * chunk n m ≤
        83 * scale (2^n) n L (chunk n m) * (catalogue m + chunk n m)) :
    2^n*m < 2^35*n^2*Nat.log 2 m*L := by
  obtain ⟨gp,gn,lg⟩ := logBudget h
  obtain ⟨_,up,_,ml⟩ := rowParams h hn gp gn
  have low : 2^24 ≤ m := by
    linarith only [h.2.1, Nat.pow_le_pow_left hn 3]
  have fbig := Nat.le_log_of_pow_le (by decide : 1 < 2) low
  have fc : catalogue m + chunk n m ≤ 4*m*Nat.log 2 m := by
    unfold catalogue chunk
    linarith only [up,Nat.mul_le_mul_left m fbig,Nat.log_le_self 2 m,low]
  have sz : m * Nat.log 2 m < 4096*n*chunk n m := by
    unfold chunk
    linarith only [ml,Nat.mul_le_mul_left m lg]
  refine unpad sz grow ?_ (by positivity)
  by_cases time : 65536*n*L ≤ 2^n*chunk n m
  · obtain ⟨i,price,rate⟩ := within time
    have kp : 0 < chunk n m := by
      have := (timeRange hn h).1
      omega
    exact priceInversion (by positivity) h.1 kp (by omega) fc price rate
  · have lim : 1 ≤ (Nat.log 2 m)^2 := Nat.one_le_pow _ _ (by omega)
    have mul := Nat.mul_le_mul_left (n*(L+2^n)) lim
    linarith only [Nat.lt_of_not_ge time,mul,Nat.zero_le (n*2^n),Nat.zero_le (n*L)]

theorem logRoom (a : ℕ) (ha : 24 ≤ a) : 2^16*(21+3*a) ≤ 2^a := by
  induction a, ha using Nat.le_induction with
  | base => decide
  | succ a _ ih => rw [pow_succ]; omega

theorem moreRoom (u i j : ℕ) (base : u*i ≤ 2^i) (ip : 1 ≤ i) (le : i ≤ j) :
    u*j ≤ 2^j := by
  induction j, le using Nat.le_induction with
  | base => exact base
  | succ j hj ih =>
    rw [pow_succ]
    have : u ≤ u*j := Nat.le_mul_of_pos_right _ (ip.trans hj)
    rw [Nat.mul_succ]
    omega

theorem eventual (large : 2^24 ≤ n) (h : Window (2^n) n m) :
    2^35*n^2*Nat.log 2 m ≤ m := by
  let a := Nat.log 2 n
  have ha : 24 ≤ a := Nat.le_log_of_pow_le (by decide) large
  have pl : 2^a ≤ n := Nat.pow_log_le_self 2 h.1.ne'
  have pu : n < 2^(a+1) := Nat.lt_pow_succ_log_self (by decide) n
  rw [pow_succ] at pu
  have low : 2^(21+3*a) ≤ m := by
    rw [pow_add, mul_comm 3 a, pow_mul]
    exact (Nat.mul_le_mul_left (2^21) (Nat.pow_le_pow_left pl 3)).trans h.2.1
  have high : 2^35*n^2*(21+3*a) ≤ 2^(21+3*a) := by
    rw [pow_add, mul_comm 3 a, pow_mul]
    have r := Nat.mul_le_mul_left ((2^a)^2) (logRoom a ha)
    have s := Nat.mul_le_mul_right (21+3*a) (Nat.pow_le_pow_left pu.le 2)
    linarith only [r,s]
  have next := moreRoom _ _ _ high (by omega) (Nat.le_log_of_pow_le (by decide) low)
  have mp : 0 < m := lt_of_lt_of_le (by positivity) low
  exact next.trans (Nat.pow_log_le_self 2 mp.ne')

variable {Ω Q : Type} [Fintype Ω] [Fintype Q]

/-- For clocked finite mixtures satisfying the question's two probability
conditions, the estimate gives a uniform lower bound for all deadlines. -/
theorem deadline (n m L : ℕ) (large : 2^24 ≤ n) (h : Window (2^n) n m)
    (D : Basis (Fin n) Bit (GaloisField 2 n)) (gen : GaloisField 2 n)
    (basis : ∀ i, D i = gen ^ (i : Fin n).val) (q : Fintype.card Q ≤ 2^n)
    (M : Ω → Machine (Q × Fin (L+1))) (A : Ω → Finset (Word (2^n)))
    (paths : ∀ r y, y ∈ A r → fast (M r) L y)
    (closed : ∀ r y, accepts (M r) y → y ∈ A r)
    (w : Ω → ℝ) (pos : ∀ r, 0 ≤ w r) (unit : ∑ r, w r = 1)
    (ρ : ℝ) (nn : 0 ≤ ρ) (tiny : 2^m * ρ ≤ 1)
    (cap : ∀ y, y ∉ yes (ordinary n) m → ∑ r ∈ univ.filter (fun r => y ∈ A r), w r ≤ ρ)
    (half : let X : Seed n m → Word (2^n) := rowTable D (Nat.pow_log_le_self 2 h.1.ne')
            (Fintype.card (Seed n m) : ℝ) ≤
              2 * (∑ r, w r * (#{s | X s ∈ A r} : ℝ))) :
    2^n*m < 2^35*n^2*Nat.log 2 m*L := by
  have hn : 8 ≤ n := by omega
  apply deadlineInversion hn h (eventual large h)
  intro time
  obtain ⟨_,rate,est⟩ := donorError n m L hn h time D gen basis q M A paths closed w pos unit ρ nn cap
  have count : (0:ℝ) < Fintype.card (Seed n m) := by exact_mod_cast Fintype.card_pos
  exact ⟨_,forceExponent hn count half nn tiny est,rate⟩

end
end TimedMask

#print axioms TimedMask.deadline
