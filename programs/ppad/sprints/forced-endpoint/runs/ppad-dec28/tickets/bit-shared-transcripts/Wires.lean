import Mathlib.Tactic

/- Simultaneous thresholds for bounded-depth shared preprocessing.
   w(s) counts input wires to gates in one level of fan-in strictly below s.
   The final support size M determines the cutoff H M for the *whole* DAG. -/
namespace Wires

theorem smallJump (K B : ℕ) (pos : 0 < K) (a : ℕ → ℕ) (bound : ∀ i, a i ≤ B) :
    ∃ i < K, K * (a (i+1) - a i) ≤ B := by
  by_contra! bad
  have big (i : ℕ) (hi : i ≤ K) : i * (B+1) ≤ K * a i := by
    induction i with
    | zero => simp
    | succ i ih =>
      have prev := ih (by omega)
      have step := bad i hi
      rw [Nat.mul_sub] at step
      rw [Nat.succ_mul]
      omega
  have p := Nat.le_of_mul_le_mul_left (big K le_rfl) pos
  have q := bound K
  omega

/-- K is the number of trials per unit of previous support.
    The extra summand s ensures strict growth independent of H. -/
def cap (K : ℕ) (H : ℕ → ℕ) : ℕ → ℕ → ℕ
  | 0, m => H m
  | d+1, m => (fun s => s + cap K H d (m*s) + 1)^[K*m] 1

def cheap (K B : ℕ) (H : ℕ → ℕ) (finalSize : ℕ) : ℕ → List (ℕ → ℕ) → Prop
  | m, [] => finalSize = m
  | m, w :: ws => ∃ s > 0, (K*m) * (w (H finalSize) - w s) ≤ B ∧
      cheap K B H finalSize (m*s) ws

theorem cutoffs (K B : ℕ) (H : ℕ → ℕ) (pos : 0 < K)
    (ws : List (ℕ → ℕ)) (bounded : ∀ w ∈ ws, Monotone w ∧ ∀ i, w i ≤ B)
    (m : ℕ) (hm : 0 < m) :
    ∃ M > 0, H M ≤ cap K H ws.length m ∧ cheap K B H M m ws := by
  induction ws generalizing m with
  | nil => exact ⟨m,hm,le_rfl,rfl⟩
  | cons w ws ih =>
    obtain ⟨mono,bd⟩ := bounded w (by simp)
    let step (s : ℕ) := s + cap K H ws.length (m*s) + 1
    let seq (i : ℕ) := step^[i] 1
    have rise (i : ℕ) : seq i < seq (i+1) := by
      unfold seq
      rw [Function.iterate_succ_apply']
      unfold step
      omega
    have increasing : StrictMono seq := strictMono_nat_of_lt_succ rise
    obtain ⟨i,lt,good⟩ :=
      smallJump (K*m) B (by positivity) (fun j => w (seq j)) (fun j => bd _)
    have p : 0 < seq i := lt_of_lt_of_le (show 0 < seq 0 from Nat.zero_lt_one)
      (increasing.monotone (Nat.zero_le i))
    obtain ⟨M,pm,lim,rest⟩ :=
      ih (fun f hf => bounded f (by simp [hf])) (m * seq i) (by positivity)
    have next : H M ≤ seq (i+1) := by
      change H M ≤ step^[i+1] 1
      rw [Function.iterate_succ_apply']
      change H M ≤ seq i + cap K H ws.length (m * seq i) + 1
      omega
    refine ⟨M,pm,?_,seq i,p,?_,rest⟩
    · exact next.trans (increasing.monotone lt)
    · exact le_trans (Nat.mul_le_mul_left _ (Nat.sub_le_sub_right (mono next) _)) good

#print axioms cutoffs
end Wires
