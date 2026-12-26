import Std

namespace HostOverlap

/- Weight 'a' precedes one bit 'e'. At reverse step i recover its
   complement from the current one-hot count and the prefix thresholds. -/
theorem threshold (a e k : Nat) (he : e ≤ 1) :
    k+1 ≤ a+e ↔ k+1 ≤ a ∨ (e = 1 ∧ k ≤ a) := by omega

theorem complement (i a e : Nat) (ha : a < i) :
    (∃ k, k < i ∧ a+e = k ∧ k ≤ a) ↔ e = 0 := by
  constructor
  · rintro ⟨k, _, he, h⟩
    omega
  · intro he
    exact ⟨a, ha, by omega, Nat.le_refl a⟩

theorem previous (a e k : Nat) (he : e ≤ 1) :
    a = k ↔ (a+e = k ∧ e = 0) ∨ (a+e = k+1 ∧ e = 1) := by omega

/- M live count inputs, q NOTs, A an upper bound on edges per hard seed.
   The seed and final AND costs have already been summed. -/
theorem source_cost {N M A q : Nat} (large : 80 ≤ N) (half : 2*(M+1) ≤ N)
    (small : 512*(A*A) ≤ N) (hq : q ≤ N) :
    2 + 7*(M*(M+1))/2 + 4*M + q + 58*(M*(A*A)) + N ≤ N*N := by
  have sq := Nat.mul_le_mul (show 2*M ≤ N by omega) half
  rw [Nat.mul_mul_mul_comm, Nat.mul_assoc 2 2] at sq
  have seed := Nat.mul_le_mul (show 2*M ≤ N by omega) small
  rw [Nat.mul_mul_mul_comm, Nat.mul_assoc 2 512] at seed
  have linear := Nat.mul_le_mul_right N large
  omega

theorem fits {N w B : Nat} (size : 4*N < B*w) (hb : 4 ≤ B) (hw : 0 < w) :
    2*(N/w + 1) ≤ B := by
  have h : w * (4 * (N/w)) < w * B := by
    rw [Nat.mul_left_comm, Nat.mul_comm w B]
    exact Nat.lt_of_le_of_lt (Nat.mul_le_mul_left 4 (Nat.mul_div_le N w)) size
  have : 4 * (N/w) ≤ B := Nat.le_of_mul_le_mul_left (Nat.le_of_lt h) hw
  omega

theorem retained {N L c d p : Nat} (size : N < 2^(L+1))
    (floorD : 2^d ≤ L) (budget : L = p+c+d) (two : 2 ≤ p) :
    2*(N/(2^(c+3)*(L+1)) + 1) ≤ 2^p := by
  apply fits
  · have upper := Nat.mul_lt_mul_of_pos_left size (show 0 < 4 by decide)
    apply Nat.lt_of_lt_of_le upper
    have e : 2^(L+1) = 2^p * 2^(c+1) * 2^d := by
      rw [show L+1 = p+(c+1)+d by omega, Nat.pow_add, Nat.pow_add 2 p]
    rw [e, show c+3 = c+1+2 by omega, Nat.pow_add 2 (c+1)]
    have h := Nat.mul_le_mul_left (4 * (2^p * 2^(c+1))) (show 2^d ≤ L+1 by omega)
    change 4 * (2^p * 2^(c+1) * 2^d) ≤ 2^p * (2^(c+1) * 4 * (L+1))
    simpa only [Nat.mul_assoc, Nat.mul_left_comm, Nat.mul_comm] using h
  · obtain ⟨u, hu⟩ := Nat.exists_eq_add_of_le two
    rw [hu, Nat.pow_add]
    have : 0 < 2^u := Nat.pow_pos (by decide)
    omega
  · exact Nat.mul_pos (Nat.pow_pos (by decide)) (by omega)

/- Sum local ranks at dyadic scales. Start of the paid tail is i=3. -/
def tail (r : Nat → Nat) (i : Nat) : Nat → Nat
  | 0 => 0
  | n+1 => r i + tail r (i+1) n

theorem shares {L M : Nat} {r : Nat → Nat}
    (price : ∀ i, 3 ≤ i → 2^(i+1) * ((L+1) * r i) ≤ (i+1)*M)
    (n i : Nat) (hi : 3 ≤ i) :
    2^i * ((L+1) * tail r i n) ≤ (i+2)*M := by
  induction n generalizing i with
  | zero => simp [tail]
  | succ n ih =>
    have step := Nat.add_le_add (price i hi) (ih (i+1) (by omega))
    rw [← Nat.mul_add, ← Nat.mul_add, Nat.pow_succ, Nat.mul_comm (2^i) 2,
        Nat.mul_assoc 2, ← Nat.add_mul] at step
    rw [show i+1+(i+1+2) = 2*(i+2) by omega, Nat.mul_assoc] at step
    exact Nat.le_of_mul_le_mul_left step (by decide : 0 < 2)

theorem tail_fits {L M p d : Nat} {r : Nat → Nat}
    (price : ∀ i, 3 ≤ i → 2^(i+1) * ((L+1) * r i) ≤ (i+1)*M)
    (live : M+1 = 2^(p+d)) (hd : 2^d ≤ L) (n : Nat) :
    tail r 3 n < 2^p := by
  have h := shares price n 3 (Nat.le_refl _)
  have u := Nat.mul_le_mul_left (tail r 3 n) (show 2^d ≤ L+1 by omega)
  rw [Nat.mul_comm (tail r 3 n) (L+1)] at u
  rw [Nat.pow_add] at live
  apply Classical.byContradiction
  intro bad
  have bound := Nat.mul_le_mul_right (2^d) (show 2^p ≤ tail r 3 n by omega)
  omega

/- At the decoded rank the threshold on R + f_i recovers the i-th bit. -/
theorem and_read {α : Type} (R : Nat) (f : α → Nat) :
    (∀ i, R+1 ≤ R + f i) ↔ (∀ i, 1 ≤ f i) := by
  constructor <;> intro h i <;> specialize h i <;> omega

#print axioms tail_fits
#print axioms and_read
#print axioms complement
#print axioms previous
#print axioms source_cost
#print axioms retained
end HostOverlap
