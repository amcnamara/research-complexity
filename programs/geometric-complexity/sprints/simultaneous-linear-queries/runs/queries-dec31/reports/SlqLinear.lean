import SlqSample
import SlqSigned

/- A finite version of the partial-capture lower estimate.
   Keep q fixed while the matrix side increases. -/
namespace SlqLinear
open SlqQuery SlqSample SlqStep
noncomputable section

variable {u q j b : ℕ}

theorem exponent (hu : 1 < u) (size : (8*q^2)^q ≤ u)
    (bound : (u^4)^u ≤ (u^4)^j * (8*q^2*u)^b) :
    4*(q*u) ≤ 4*(q*j) + q*b + b := by
  have step : (8*q^2*u)^q ≤ u^(q+1) := by
    rw [mul_pow,pow_succ' u q]
    exact Nat.mul_le_mul_right _ size
  have e := Nat.pow_le_pow_left bound q
  rw [mul_pow,show ((8*q^2*u)^b)^q = ((8*q^2*u)^q)^b by
    rw [← pow_mul, Nat.mul_comm b, pow_mul]] at e
  have h := e.trans (Nat.mul_le_mul_left _ (Nat.pow_le_pow_left step b))
  rw [← pow_mul,← pow_mul,← pow_mul,← pow_mul,← pow_mul,← pow_add] at h
  have v := (Nat.pow_le_pow_iff_right hu).mp h
  nlinarith

theorem parameters (hq : 2 ≤ q) (big : 48*q^2 ≤ u) (hb : b ≤ 6*u) :
    let j := u / q
    0 < j ∧ j ≤ u ∧ b ≤ j^2 ∧ j^2 ≤ u^3 ∧ u^3 ≤ 8*q^2*u*(j^2-b) := by
  let j := u / q
  have hqp : 0 < q := by omega
  have hqu : q ≤ u := by nlinarith
  have hu : 0 < u := by omega
  have hj : 0 < j := Nat.div_pos hqu hqp
  have ju : j ≤ u := Nat.div_le_self _ _
  have cover : u ≤ 2*q*j := by
    have under : u < q * (j+1) := by
      have := Nat.mod_lt u hqp
      have e : u%q + q*j = u := Nat.mod_add_div u q
      rw [Nat.mul_add, Nat.mul_one]
      omega
    have l := Nat.mul_le_mul_left q (show j+1 ≤ 2*j by omega)
    nlinarith
  have sq : u^2 ≤ 4*q^2*j^2 := by
    exact (Nat.pow_le_pow_left cover 2).trans_eq (by ring)
  have cap : 12*u ≤ j^2 := by
    apply Nat.le_of_mul_le_mul_left _ (show 0 < 4*q^2 from by positivity)
    nlinarith [Nat.mul_le_mul_right u big]
  refine ⟨hj,ju,show b ≤ j^2 by omega,(Nat.pow_le_pow_left ju 2).trans
    (Nat.pow_le_pow_right hu (by decide)),?_⟩
  calc
    u^3 = u^2*u := by ring
    _ ≤ 4*q^2*j^2*u := Nat.mul_le_mul_right _ sq
    _ = (4*q^2*u)*j^2 := by ring
    _ ≤ (4*q^2*u)*(2*(j^2-b)) := Nat.mul_le_mul_left _ (by omega)
    _ = 8*q^2*u*(j^2-b) := by ring

/-- No restriction on the common policy or real coefficients. -/
theorem lower (hq : 2 ≤ q) (big : 48*q^2 ≤ u) (size : (8*q^2)^q ≤ u) :
    5*(q*u) ≤ q*T u + 11*u := by
  by_cases high : 6*u ≤ T u
  · nlinarith [Nat.mul_le_mul_left q high]
  let j := u / q
  let b := T u - (u-j)
  have hb : b ≤ 6*u := by unfold b; omega
  have hu : 1 < u := by nlinarith
  obtain ⟨hj,ju,bw,room,cond⟩ := parameters hq big hb
  have pay : T u ≤ b + (u-j) := by unfold b; omega
  have price := finiteBound (by omega) hj ju bw room pay cond
  have div : j^2 / j = j := by rw [pow_two,Nat.mul_div_cancel _ hj]
  change (u^4)^u ≤ (u^4)^(j^2/j) * (8*q^2*u)^b at price
  rw [div] at price
  have exp := exponent hu size price
  have jq : q*j ≤ u := Nat.mul_div_le _ _
  have qu : 2*u ≤ q*u := Nat.mul_le_mul_right _ hq
  have bp : 0 < b := by
    by_contra! h
    rw [show b = 0 by omega,mul_zero] at exp
    omega
  have beq : b + u = T u + j := by unfold b at *; omega
  have eq := congrArg (fun t => q*t) beq
  simp only [mul_add] at eq
  omega

#print axioms exponent
#print axioms parameters
#print axioms lower

theorem asymptotic (ε : ℝ) (he : 0 < ε) :
    ∃ U : ℕ, ∀ u ≥ U, (5 - ε) * (u : ℝ) ≤ T u := by
  obtain ⟨k,hk⟩ := exists_nat_gt (11 / ε)
  let q := k+2
  refine ⟨max (48*q^2) ((8*q^2)^q), fun u hu => ?_⟩
  have h := lower (show 2 ≤ q by unfold q; omega) (le_trans (le_max_left _ _) hu)
    (le_trans (le_max_right _ _) hu)
  have h' : 5 * ((q : ℝ)*u) ≤ (q : ℝ)*T u + 11*(u : ℝ) := by exact_mod_cast h
  have hq : 0 < (q : ℝ) := by unfold q; positivity
  have hscale : 11 ≤ (q : ℝ) * ε :=
    (div_le_iff₀ he).mp (hk.le.trans (Nat.cast_le.mpr (Nat.le_add_right k 2)))
  apply le_of_mul_le_mul_left _ hq
  linarith [mul_le_mul_of_nonneg_right hscale (Nat.cast_nonneg (α := ℝ) u)]

/-- Independent direct check of one nonzero request at every side ≥ 2. -/
theorem one (hu : 2 ≤ u) : u ≤ T u := by
  have hpow : 1 < u^4 := by
    simpa using Nat.pow_lt_pow_left (show 1 < u by omega) (by decide : 4 ≠ 0)
  let a : Request u := fun _ => ⟨1,hpow⟩
  obtain ⟨D,S,hs,ok⟩ := (attained u).1
  let f : Unit → Request u := fun _ => a
  have ind : LinearIndependent ℝ (SlqCapture.point ∘ f) := by
    rw [Fintype.linearIndependent_iff]
    intro g hz i
    have h := congrFun hz (⟨0,by omega⟩ : Fin u)
    simpa [f,a,SlqCapture.point] using h
  have h := SlqCapture.joint f ind D S ok (S a) (fun _ _ h => h)
  simpa using h.trans (hs a)

#print axioms asymptotic
#print axioms one

theorem logSmall (hu : 128 ≤ u) : 2*(Nat.log 2 u + 1) ≤ u := by
  have aux (k : ℕ) (hk : 3 ≤ k) : 2*(k+1) ≤ 2^k := by
    induction k, hk using Nat.le_induction with
    | base => decide
    | succ k _ ih => rw [pow_succ]; omega
  have h : 3 ≤ Nat.log 2 u := Nat.le_log_of_pow_le (by decide) (by omega)
  exact (aux _ h).trans (Nat.pow_log_le_self 2 (by omega))

theorem length {n : ℕ} (size : u = n / 5) (hu : 128 ≤ u) :
    n ≤ 20 * (Nat.log 2 n + 1) * steps n u := by
  have r : reg u ≤ 5*(Nat.log 2 u+1) := by
    apply (Nat.le_pow_iff_clog_le (by decide : 1 < 2)).mp
    rw [Nat.mul_comm 5, pow_mul]
    exact Nat.pow_le_pow_left (Nat.lt_pow_succ_log_self (by decide) u).le _
  have rp : 0 < reg u := by
    have := registers (show 0 < u by omega)
    have h : 7 ≤ Nat.log 2 u := Nat.le_log_of_pow_le (by decide) hu
    omega
  have half := logSmall hu
  have one : 1 ≤ steps n u := Nat.div_pos (by omega) (by omega)
  have upper : n < 2*reg u*(steps n u+1) := by
    have he : n%(2*reg u) + 2*reg u * steps n u = n := Nat.mod_add_div _ _
    have hm := Nat.mod_lt n (show 0 < 2*reg u by omega)
    rw [mul_add,mul_one]
    omega
  have logs := Nat.log_mono_right (b := 2) (show u ≤ n by omega)
  calc
    n ≤ 2*reg u*(steps n u+1) := upper.le
    _ ≤ (10*(Nat.log 2 n+1))*(2*steps n u) := Nat.mul_le_mul (by omega) (by omega)
    _ = _ := by ring

/-- A numerical consequence below the reviewed geometric baseline.
    The exact transfers are separate and use their own physical minima. -/
theorem prices {n : ℕ} (size : u = n / 5) (hu : 128 ≤ u) :
    n^2 ≤ 120*(Nat.log 2 n+1) * SlqSigned.G n ∧
    n^2 ≤ 120*(Nat.log 2 n+1) * SlqNative.V n := by
  have lowerBound : n^2 ≤ 120*(Nat.log 2 n+1) * (steps n u * T u) := by
    have hs := one (show 2 ≤ u by omega)
    exact calc
      n^2 = n*n := pow_two _
      _ ≤ (20 * (Nat.log 2 n + 1) * steps n u) * (6*T u) :=
        Nat.mul_le_mul (length size hu) (by omega)
      _ = _ := by ring
  exact ⟨lowerBound.trans (Nat.mul_le_mul_left _ (SlqSigned.transfer size hu)),
    lowerBound.trans (Nat.mul_le_mul_left _ (SlqNative.transfer size hu))⟩

/-- Linear sampling charge and the two checked transfers, without
    exchanging a limit with a choice of physical representation. -/
theorem sampledPrices (ε : ℝ) (he : 0 < ε) :
    ∃ U : ℕ, ∀ n u : ℕ, u = n / 5 → U ≤ u →
      (steps n u : ℝ) * ((5-ε) * u) ≤ SlqSigned.G n ∧
      (steps n u : ℝ) * ((5-ε) * u) ≤ SlqNative.V n := by
  obtain ⟨U,hU⟩ := asymptotic ε he
  refine ⟨max 128 U, fun n u size hu => ?_⟩
  have b := mul_le_mul_of_nonneg_left (hU u (by omega))
    (Nat.cast_nonneg (α := ℝ) (steps n u))
  constructor
  · exact b.trans (by exact_mod_cast SlqSigned.transfer size (by omega))
  · exact b.trans (by exact_mod_cast SlqNative.transfer size (by omega))

#print axioms length
#print axioms prices
#print axioms sampledPrices
end
end SlqLinear
