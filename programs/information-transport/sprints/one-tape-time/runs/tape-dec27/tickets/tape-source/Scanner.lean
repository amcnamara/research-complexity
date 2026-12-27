import Deadline

/-!
Counterexample to a word before *all* sound machines at one length.
A control state counts pairs. Work cell zero distinguishes their two bits.
-/
namespace Transport
open Adaptive
variable {N : ℕ} {x y : Word N}

abbrev PairState (N : ℕ) := Fin (N/2+1)
def pairAt (N t : ℕ) : PairState N := ⟨min (t/2) (N/2), by omega⟩
def phase (t : ℕ) : Bool := decide (t%2 = 1)

def scanner (x : Word N) : Machine (PairState N) where
  start := pairAt N 0
  final q := q.val = N/2
  step q i old q' new adv dir :=
    ∃ j : Fin N, q = pairAt N j.val ∧ old = phase j.val ∧ i = some (x j) ∧
      q' = pairAt N (j.val+1) ∧ new = phase (j.val+1) ∧ adv = true ∧ dir = none

theorem scanSelf (x : Word N) : fast (scanner x) N x := by
  let a : Path (PairState N) := ⟨pairAt N, id, fun _ => 0,
    fun t i => if i = 0 then phase t else false⟩
  refine ⟨N,le_rfl,a,rfl,rfl,rfl,?_,?_,?_,?_⟩
  · intro i
    simp [a,phase]
  · intro i hi
    refine ⟨true,none,⟨⟨i,hi⟩,rfl,rfl,?_,rfl,rfl,rfl,rfl⟩,rfl,?_⟩
    · exact dif_pos hi
    · exact (min_eq_right hi).symm
  · intro i _ j hj
    change j ≠ 0 at hj
    simp [a,hj]
  · exact min_self _

theorem scanOnly (ev : N%2 = 0) (h : accepts (scanner x) y) : y = x := by
  obtain ⟨t,a,r⟩ := h
  have inv (i : ℕ) (hi : i ≤ t) :
      i ≤ N ∧ a.q i = pairAt N i ∧ a.p i = i ∧ a.h i = 0 ∧
        a.tape i 0 = phase i ∧ ∀ j : Fin N, j.val < i → y j = x j := by
    induction i with
    | zero =>
      exact ⟨Nat.zero_le _, r.start, r.zero, r.home, r.blank 0, fun _ h0 => by omega⟩
    | succ i ih =>
      obtain ⟨le,st,pos,head,bit,agree⟩ := ih (by omega)
      obtain ⟨adv,dir,⟨j,eq,old,read,post,new,rfl,rfl⟩,hmv,pmv⟩ := r.next i hi
      have index : i = j.val := by
        have qeq := congrArg Fin.val (st.symm.trans eq)
        change min (i/2) (N/2) = min (j.val/2) (N/2) at qeq
        rw [head,bit] at old
        simp only [phase,decide_eq_decide] at old
        omega
      rw [← index] at post new
      rw [head] at new
      have lt : i < N := index ▸ j.isLt
      refine ⟨lt, post, ?_, hmv.trans head, new, ?_⟩
      · rw [pmv,pos]
        exact min_eq_right lt
      · intro k hk
        by_cases early : k.val < i
        · exact agree k early
        have keq : k = j := Fin.ext (by omega)
        rw [pos, index] at read
        rw [keq]
        simpa only [symbol, dif_pos j.isLt, Option.some.injEq] using read
  obtain ⟨le,st,_,_,_,agree⟩ := inv t le_rfl
  have fin := r.accept
  change (a.q t).val = N/2 at fin
  rw [st] at fin
  change min (t/2) (N/2) = N/2 at fin
  exact funext fun j => agree j (by omega)

theorem linearFits {n m : ℕ} (hn : 8 ≤ n) (lo : 2097152*n^3 ≤ m) :
    2^n ≤ publishedLimit n m := by
  have pos : 0 < n := by omega
  have m0 : 2^16 ≤ m := by
    have p : 0 < n^3 := by positivity
    omega
  have log := Nat.le_log_of_pow_le (by decide : 1 < 2) m0
  unfold publishedLimit
  rw [Nat.le_div_iff_mul_le (by positivity), mul_assoc (2^n) m]
  apply Nat.mul_le_mul_left
  have e : 8*n^2 ≤ n^3 := by
    rw [pow_succ, mul_comm 8]
    exact Nat.mul_le_mul_left _ hn
  linarith only [e, lo, Nat.mul_le_mul_left m log]

/-- Even within the N-state bound, for every YES table there is a sound
machine with that singleton language and an accepting run by the deadline. -/
theorem noCommonWord {n m : ℕ} (hn : 8 ≤ n) (lo : 2097152*n^3 ≤ m)
    (x : Word (2^n)) (hx : x ∈ yes (ordinary n) m) :
    Fintype.card (PairState (2^n)) ≤ 2^n ∧
      (∀ y, accepts (scanner x) y → y ∈ yes (ordinary n) m) ∧
      fast (scanner x) (publishedLimit n m) x := by
  have pos : 0 < n := by omega
  have sz := Nat.pow_le_pow_right (by decide : 0 < 2) (show 1 ≤ n by omega)
  have ev : 2^n % 2 = 0 := Nat.mod_eq_zero_of_dvd (dvd_pow_self 2 pos.ne')
  obtain ⟨t,lt,a,r⟩ := scanSelf x
  refine ⟨?_,fun y hy => (scanOnly ev hy).symm ▸ hx,t,lt.trans (linearFits hn lo),a,r⟩
  rw [Fintype.card_fin]
  omega

end Transport

#print axioms Transport.scanSelf
#print axioms Transport.scanOnly
#print axioms Transport.linearFits
#print axioms Transport.noCommonWord
