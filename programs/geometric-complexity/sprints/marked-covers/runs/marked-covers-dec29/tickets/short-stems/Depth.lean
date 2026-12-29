import Std

/- Only the numerical interface to the mesh proof, with n tiles before
   and m after a maximal matching of eligible edges. -/
namespace ShortStems

structure Round (n m : Nat) where
  d1 : Nat
  d2 : Nat
  d3 : Nat
  d4 : Nat
  good : Nat
  bad : Nat
  pairs : Nat
  partition : d1 + d2 + d3 + d4 = n
  handshake : d1 + 2*d2 + 3*d3 + 4*d4 + 2 = 2*n
  edges : good + bad + 1 = n
  forest : bad ≤ d3 + d4
  maximal : good ≤ 5*pairs
  contraction : m + pairs = n

theorem shrink {n m : Nat} (r : Round n m) : 10*m ≤ 9*n := by
  cases r
  omega

/-- Number of tiles, number of shells, sum over all spheres including cap. -/
inductive Schedule : Nat → Nat → Nat → Prop where
  | cap {n : Nat} (pos : 1 ≤ n) (stop : n ≤ 2) : Schedule n 0 n
  | step {n m h s : Nat} (r : Round n m) (tail : Schedule m h s) :
      Schedule n (h+1) (n+s)

theorem cost {n h s : Nat} (sch : Schedule n h s) :
    s ≤ 10*n ∧ 10^h ≤ 9^h*n := by
  induction sch with
  | cap pos _ =>
    simp only [Nat.pow_zero, Nat.one_mul]
    omega
  | @step n m h s r _ ih =>
    have cut := shrink r
    constructor
    · omega
    · calc
        10^(h+1) = 10^h*10 := Nat.pow_succ _ _
        _ ≤ 9^h*m*10 := Nat.mul_le_mul_right _ ih.2
        _ = 9^h*(10*m) := by rw [Nat.mul_assoc, Nat.mul_comm m]
        _ ≤ 9^h*(9*n) := Nat.mul_le_mul_left _ cut
        _ = 9^(h+1)*n := by rw [Nat.pow_succ, Nat.mul_assoc]

theorem depth {n h s k : Nat} (sch : Schedule n h s) (scale : n ≤ 2^k) :
    h ≤ 7*k := by
  have seven : 9^(7*k)*n ≤ 10^(7*k) := by
    apply Nat.le_trans (Nat.mul_le_mul_left _ scale)
    rw [Nat.pow_mul, Nat.pow_mul 10, ← Nat.mul_pow]
    exact Nat.pow_le_pow_left (by decide) k
  apply Nat.le_of_not_gt
  intro excess
  obtain ⟨t, ht⟩ := Nat.exists_eq_add_of_lt excess
  rw [Nat.add_assoc] at ht
  have bad := (cost sch).2
  rw [ht, Nat.pow_add, Nat.pow_add 9, Nat.mul_right_comm (9^(7*k))] at bad
  have strict : 9^(t+1) < 10^(t+1) := Nat.pow_lt_pow_left (by decide) (by omega)
  have contradiction := Nat.lt_of_le_of_lt bad
    (Nat.lt_of_le_of_lt (Nat.mul_le_mul_right _ seven)
      (Nat.mul_lt_mul_of_pos_left strict (Nat.pow_pos (by decide))))
  exact (Nat.lt_irrefl _) contradiction

theorem counts {n h s k m w : Nat} (sch : Schedule n h s) (scale : n ≤ 2^k) :
    (176+144)*n + 2*112*s + 64 + 64*m + 192*(15+w)
      ≤ 2560*n + 64 + 64*m + 192*(15+w) ∧
    2*(2*h+5)+4 ≤ 28*k+14 ∧
    2*(2*(2*h+5)+4)+4 ≤ 56*k+32 := by
  have := depth sch scale
  have := (cost sch).1
  omega

#print axioms shrink
#print axioms cost
#print axioms depth
#print axioms counts

end ShortStems
