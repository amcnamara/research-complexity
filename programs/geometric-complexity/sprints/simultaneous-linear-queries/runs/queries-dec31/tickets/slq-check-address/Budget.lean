import Mathlib.Data.Nat.Choose.Bounds
import Mathlib.Data.Nat.Log
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Ring

/- Independent integer audit of the iterated schedule in slq-address.
   A stage has m unrestricted positions and 2*d restricted ones.
   We bound the reciprocal loss, so successive losses can be added. -/
namespace AddressBudget
open Finset

def spare (m d : ℕ) := 2*(m+2*d)+2
def rows (m d : ℕ) := 2^m - spare m d
def cols (m d : ℕ) := (m+2*d).choose m * 2^m
def layer (m d i : ℕ) := (m+2*d).choose (m+i) * 4^(m+i)
def paths (m d : ℕ) := ∑ i ∈ range (2*d+1), layer m d i

theorem nextLayer (m d i : ℕ) :
    (m+1)*layer m d (i+1) ≤ (8*d)*layer m d i := by
  unfold layer
  rw [← Nat.add_assoc, pow_succ]
  calc
    _ ≤ (m+i+1)*((m+2*d).choose (m+i+1) * (4^(m+i)*4)) :=
      Nat.mul_le_mul_right _ (by omega)
    _ = ((m+2*d).choose (m+i+1) * (m+i+1)) * (4^(m+i)*4) := by ring
    _ ≤ ((m+2*d).choose (m+i) * (2*d)) * (4^(m+i)*4) := by
      rw [Nat.choose_succ_right_eq]
      exact Nat.mul_le_mul_right _ (Nat.mul_le_mul_left _ (by omega))
    _ = _ := by ring

theorem tail (m d : ℕ) :
    ∃ T, paths m d = 2^m*cols m d + T ∧ (m+1)*T ≤ 8*d*paths m d := by
  refine ⟨∑ i ∈ range (2*d), layer m d (i+1), ?_, ?_⟩
  · unfold paths
    rw [sum_range_succ', add_comm]
    congr 1
    unfold layer cols
    rw [Nat.add_zero, show 4 = (2:ℕ)*2 by decide, mul_pow]
    ring
  · calc
      _ = ∑ i ∈ range (2*d), (m+1)*layer m d (i+1) := by rw [mul_sum]
      _ ≤ ∑ i ∈ range (2*d), 8*d*layer m d i := by
        exact sum_le_sum (fun i _ => nextLayer m d i)
      _ ≤ _ := by
        rw [← mul_sum]
        apply Nat.mul_le_mul_left
        unfold paths
        rw [sum_range_succ]
        omega

theorem reserve {k : ℕ} (hk : 16 ≤ k) : 2052*(k+3) ≤ 2^k := by
  induction k, hk using Nat.le_induction with
  | base => decide
  | succ k hk ih => rw [pow_succ]; omega

/-- Charge both the binomial tail and the loss from reserving common bases. -/
theorem loss {m d k : ℕ} (hk : 16 ≤ k) (hd : d ≤ k+2)
    (lo : 2^k ≤ 64*m) (hi : 64*m ≤ 2^(k+1)) :
    2^k*paths m d ≤ 2^k*(rows m d*cols m d) + 513*(k+2)*paths m d := by
  have hr := reserve hk
  rw [pow_succ] at hi
  have hsp : spare m d ≤ 2^k := by unfold spare; omega
  have hscaled : 2^k*spare m d ≤ 2^m := by
    refine (Nat.mul_le_mul_left _ hsp).trans ?_
    rw [← pow_add]
    exact Nat.pow_le_pow_right (by decide) (by omega)
  have small : spare m d ≤ 2^m :=
    hsp.trans (Nat.pow_le_pow_right (by decide) (by omega))
  obtain ⟨T, ht, hT⟩ := tail m d
  have hcost : 2^k*T ≤ 512*(k+2)*paths m d := by
    calc
      _ ≤ (64*(m+1))*T := Nat.mul_le_mul_right _ (by omega)
      _ ≤ 64*(8*d*paths m d) := by rw [Nat.mul_assoc]; exact Nat.mul_le_mul_left _ hT
      _ ≤ _ := by rw [← Nat.mul_assoc]; exact Nat.mul_le_mul_right _ (by omega)
  have hslack : 2^k*spare m d*cols m d ≤ paths m d :=
    (Nat.mul_le_mul_right _ hscaled).trans (by omega)
  have hs : 2^m*cols m d = rows m d*cols m d + spare m d*cols m d := by
    rw [← Nat.add_mul, rows, Nat.sub_add_cancel small]
  have eq : 2^k*paths m d = 2^k*(rows m d*cols m d) +
      2^k*spare m d*cols m d + 2^k*T := by
    rw [ht, hs]
    ring
  have h := Nat.mul_le_mul_right (paths m d) (show 1 + 512*(k+2) ≤ 513*(k+2) by omega)
  rw [Nat.add_mul, one_mul] at h
  omega

/-- Multiplier for the remaining slack at the lower edge of bin k. -/
def credit (k : ℕ) := 2^k + 2052*(k+3)

theorem advance {m d k : ℕ} (hk : 16 ≤ k) (hd : d ≤ k+2)
    (lo : 2^k ≤ 64*m) (hi : 64*m ≤ 2^(k+1)) :
    credit (k+1)*paths m d ≤ 2*credit k*(rows m d*cols m d) := by
  let E := 513*(k+2)
  have h := loss hk hd lo hi
  have hb : 2*credit k ≤ 4*2^k := by unfold credit; have := reserve hk; omega
  apply Nat.le_of_mul_le_mul_left _ (Nat.pow_pos (n := k) (by decide : 0 < 2))
  apply Nat.le_of_add_le_add_right (b := 4*2^k*(E*paths m d))
  calc
    _ = 2*credit k*(2^k*paths m d) := by unfold credit E; rw [pow_succ]; ring
    _ ≤ 2*credit k*(2^k*(rows m d*cols m d) + E*paths m d) := Nat.mul_le_mul_left _ h
    _ ≤ _ := by
      rw [Nat.mul_add, show 2*credit k*(2^k*(rows m d*cols m d)) =
          2^k*(2*credit k*(rows m d*cols m d)) by ring]
      exact Nat.add_le_add_left (Nat.mul_le_mul_right _ hb) _

/-- Run t f R J N allows any d with the required upper bound. The actual
    construction also needs 2*t ≤ 2^d for spanning. -/
inductive Run : ℕ → ℕ → ℕ → ℕ → ℕ → Prop
  | done {t} (stop : t < 65536) : Run t t 1 1 1
  | step {t d f R J N} (active : 65536 ≤ t) (digit : 2^d ≤ 4*t)
      (rest : Run (t/2) f R J N) :
      Run t f (rows (t/64) d * R) (cols (t/64) d * J) (paths (t/64) d * N)

theorem sizeStep {k t d : ℕ} (hk : 16 ≤ k) (lo : 2^k ≤ t) (hi : t < 2^(k+1))
    (hd : d ≤ k+2) :
    t*rows (t/64) d*2^(t/64+2*d) < 2^(t/2) ∧
    rows (t/64) d ≤ 2^(t/64) ∧ cols (t/64) d ≤ 2^(t/16) := by
  have hr := reserve hk
  have hrow : rows (t/64) d ≤ 2^(t/64) := Nat.sub_le _ _
  refine ⟨?_, hrow, ?_⟩
  · refine (Nat.mul_le_mul_right _ (Nat.mul_le_mul hi.le hrow)).trans_lt ?_
    rw [← pow_add, ← pow_add]
    exact Nat.pow_lt_pow_right (by decide) (by omega)
  · unfold cols
    refine (Nat.mul_le_mul_right _
      (Nat.choose_le_two_pow _ _ (by omega : 0 < t/64+2*d)).le).trans ?_
    rw [← pow_add]
    exact Nat.pow_le_pow_right (by decide) (by omega)

theorem cumulative {t f R J N : ℕ} (run : Run t f R J N)
    (k : ℕ) (hk : 16 ≤ k) (lo : 2^(k-1) ≤ t) (hi : t < 2^k) :
    f < 65536 ∧ R ≤ 2^(t/32) ∧ J ≤ 2^(t/8) ∧ credit k*N ≤ 2*2^k*(R*J) := by
  induction run generalizing k with
  | done stop =>
    refine ⟨stop, Nat.pow_pos (by decide), Nat.pow_pos (by decide), ?_⟩
    unfold credit
    have := reserve hk
    omega
  | @step t d f R J N active digit rest ih =>
    cases k with
    | zero => omega
    | succ k =>
      simp only [Nat.succ_sub_one] at lo
      have hbin : 16 ≤ k := by
        by_contra he
        have := Nat.pow_le_pow_right (by decide : 0 < 2) (by omega : k+1 ≤ 16)
        omega
      have hd : d ≤ k+2 := by
        by_contra he
        have h := Nat.pow_le_pow_right (by decide : 0 < 2) (by omega : k+1+2 ≤ d)
        rw [pow_add] at h
        omega
      have floor : 2^k ≤ 64*(t/64) := by
        have eq : 2^k = 64*2^(k-6) := by
          rw [show 64 = (2:ℕ)^6 by decide, ← pow_add, Nat.add_sub_of_le (by omega : 6 ≤ k)]
        rw [eq] at lo ⊢
        omega
      have next : 2^(k-1) ≤ t/2 := by
        have eq : 2^k = 2^(k-1)*2 := by rw [← pow_succ, Nat.sub_add_cancel (by omega)]
        rw [eq] at lo
        omega
      obtain ⟨hf, hR, hJ, hN⟩ := ih k hbin next (by rw [pow_succ] at hi; omega)
      obtain ⟨_, hr, hj⟩ := sizeStep hbin lo hi hd
      have hstep := advance hbin hd floor (by omega)
      refine ⟨hf, (Nat.mul_le_mul hr hR).trans ?_, (Nat.mul_le_mul hj hJ).trans ?_, ?_⟩
      · rw [← pow_add]
        exact Nat.pow_le_pow_right (by decide) (by omega)
      · rw [← pow_add]
        exact Nat.pow_le_pow_right (by decide) (by omega)
      · rw [← Nat.mul_assoc (credit (k+1))]
        refine (Nat.mul_le_mul_right N hstep).trans ?_
        calc
          _ = 2*(rows (t/64) d*cols (t/64) d)*(credit k*N) := by ring
          _ ≤ 2*(rows (t/64) d*cols (t/64) d)*(2*2^k*(R*J)) := Nat.mul_le_mul_left _ hN
          _ = _ := by rw [pow_succ]; ring


/-- P and Q enter with the upper rounding inequalities of the two ceilings.
    Coverage for the actual embedding uses the reverse inequalities with u.
    This theorem concerns the cost of every slot, even an identically zero one. -/
theorem cap {u f R J N P Q g : ℕ} (hu : 0 < u) (big : 1048576 < Nat.log 2 u)
    (run : Run (Nat.clog 2 (u^4)) f R J N)
    (fit : (f+1)*g ≤ Nat.log 2 u) (maximal : Nat.log 2 u < (f+1)*(g+1))
    (hp : P*(g*R) ≤ u+g*R) (hq : Q*J ≤ u+J) :
    let s := P*Q*N
    N ≤ 2*(R*J) ∧ Nat.log 2 u*s ≤ 1048576*u^2 ∧ s < u^2 ∧
      s*(2^(f+1)-1)^g ≤ u^3 := by
  intro s
  let L := Nat.log 2 u
  let t := Nat.clog 2 (u^4)
  change 1048576 < L at big
  change (f+1)*g ≤ L at fit
  change L < (f+1)*(g+1) at maximal
  have lu : 2^L ≤ u := Nat.pow_log_le_self _ hu.ne'
  have lt : L ≤ t := (Nat.log_mono_right (Nat.le_self_pow (by decide : 4 ≠ 0) u)).trans
    (Nat.log_le_clog 2 _)
  have tl : t ≤ (L+1)*4 := by
    apply (Nat.le_pow_iff_clog_le (by decide : 1 < 2)).mp
    rw [pow_mul]
    exact Nat.pow_le_pow_left (Nat.lt_pow_succ_log_self (by decide) _).le _
  have kt : 16 ≤ Nat.log 2 t := Nat.le_log_of_pow_le (by decide) (by omega)
  obtain ⟨hf,hR,hJ,hprod⟩ := cumulative run (Nat.log 2 t+1) (by omega)
    (Nat.pow_log_le_self 2 (by omega : t ≠ 0)) (Nat.lt_pow_succ_log_self (by decide) _)
  have hn : N ≤ 2*(R*J) := by
    apply Nat.le_of_mul_le_mul_left _ (Nat.pow_pos (n := Nat.log 2 t+1) (by decide : 0 < 2))
    rw [show 2^(Nat.log 2 t+1)*(2*(R*J)) = 2*2^(Nat.log 2 t+1)*(R*J) by ring]
    exact (Nat.mul_le_mul_right _ (Nat.le_add_right _ _)).trans hprod
  have hj : J ≤ u := hJ.trans ((Nat.pow_le_pow_right (by decide) (by omega : t/8 ≤ L)).trans lu)
  have hr : g*R ≤ u := by
    have hl := reserve (by omega : 16 ≤ L/2)
    have hg : g ≤ L := (Nat.le_mul_of_pos_left _ (by omega : 0 < f+1)).trans fit
    refine (Nat.mul_le_mul (by omega : g ≤ 2^(L/2)) hR).trans ?_
    rw [← pow_add]
    exact (Nat.pow_le_pow_right (by decide) (by omega : L/2 + t/32 ≤ L)).trans lu
  have cnt : g*s ≤ 8*u^2 := by
    calc
      _ ≤ g*(P*Q*(2*(R*J))) := Nat.mul_le_mul_left _ (Nat.mul_le_mul_left _ hn)
      _ = 2*((P*(g*R))*(Q*J)) := by ring
      _ ≤ 2*((2*u)*(2*u)) := Nat.mul_le_mul_left _ (Nat.mul_le_mul (by omega) (by omega))
      _ = _ := by ring
  have hg : L ≤ 131072*g := by
    have h := maximal.trans_le (Nat.mul_le_mul_right _ (by omega : f+1 ≤ 65536))
    omega
  have rate : L*s ≤ 1048576*u^2 := by
    calc
      _ ≤ (131072*g)*s := Nat.mul_le_mul_right _ hg
      _ ≤ 131072*(8*u^2) := by rw [Nat.mul_assoc]; exact Nat.mul_le_mul_left _ cnt
      _ = _ := by ring
  have fast : s < u^2 := by
    have h := rate.trans_lt (Nat.mul_lt_mul_of_pos_right big (Nat.pow_pos hu))
    by_contra he
    exact Nat.not_le_of_gt h (Nat.mul_le_mul_left _ (by omega))
  refine ⟨hn, rate, fast, ?_⟩
  rw [show u^3 = u^2*u by ring]
  refine Nat.mul_le_mul fast.le ((Nat.pow_le_pow_left (Nat.sub_le _ _) g).trans ?_)
  rw [← pow_mul]
  exact (Nat.pow_le_pow_right (by decide) fit).trans lu

#print axioms loss
#print axioms sizeStep
#print axioms cumulative
#print axioms cap

end AddressBudget
