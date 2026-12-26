import Eliminate

namespace NativeCheck

def lengthAt (n c A : Nat) := c * (A+1) * (n.log2+1)
def loss (c A : Nat) := (2048 * (c * (A+1)) - 1).log2 + 1

/-- Use addition to express the integer budget, so a negative right side
    cannot admit a circuit by natural-number truncation. -/
def Within (n c A q : Nat) := q + (loss c A + n.log2.log2) ≤ n.log2

variable {n c A q B : Nat}

theorem capacity (hn : 0 < n) (hc : 0 < c) (budget : Within n c A q)
    (pack : n ≤ 512 * lengthAt n c A * B) : 2^q ≤ B := by
  let C := c * (A+1)
  let r := n.log2.log2
  have ct : 2048 * C ≤ 2^(loss c A) := by
    have h := Nat.lt_log2_self (n := 2048 * C - 1)
    unfold loss
    change 2048 * C ≤ 2^((2048 * C - 1).log2 + 1)
    omega
  have ll : n.log2+1 ≤ 2^r * 2 := by
    have h := Nat.lt_log2_self (n := n.log2)
    rw [Nat.pow_succ] at h
    exact h
  have charge : 512 * lengthAt n c A ≤ 2^(loss c A + r) := by
    rw [Nat.pow_add]
    calc
      _ ≤ 512 * (C * (2^r * 2)) := Nat.mul_le_mul_left _ (Nat.mul_le_mul_left _ ll)
      _ = (1024 * C) * 2^r := by
        rw [show 1024 = 512 * 2 by decide]
        ac_rfl
      _ ≤ _ := Nat.mul_le_mul_right _ (Nat.le_trans (Nat.mul_le_mul_right C
        (by decide : 1024 ≤ 2048)) ct)
  have positive : 0 < 512 * lengthAt n c A :=
    Nat.mul_pos (by decide) (Nat.mul_pos (Nat.mul_pos hc (Nat.succ_pos _)) (Nat.succ_pos _))
  apply Nat.le_of_mul_le_mul_left _ positive
  calc
    _ = 2^q * (512 * lengthAt n c A) := Nat.mul_comm _ _
    _ ≤ 2^q * 2^(loss c A + r) := Nat.mul_le_mul_left _ charge
    _ = 2^(q + (loss c A + r)) := (Nat.pow_add _ _ _).symm
    _ ≤ 2^n.log2 := Nat.pow_le_pow_right (by decide) budget
    _ ≤ n := Nat.log2_self_le (Nat.ne_of_gt hn)
    _ ≤ _ := pack

theorem largeSeed (n : Nat) (hc : 0 < c) (ha : 0 < A) :
    n^A < 2^(lengthAt n c A / c) := by
  unfold lengthAt
  rw [Nat.mul_assoc, Nat.mul_div_cancel_left _ hc, Nat.mul_comm (A+1), Nat.pow_mul]
  exact Nat.lt_of_lt_of_le (Nat.pow_lt_pow_left Nat.lt_log2_self (Nat.ne_of_gt ha))
    (Nat.pow_le_pow_right (Nat.pow_pos (by decide)) (Nat.le_succ _))

/-- A projection is a single wiring valid for every assignment to the copies.
    The geometry of such a projection and the positive lower bound are premises. -/
theorem transfer {X : Type} {S : Pool X} {F : Wire X} {s : Nat}
    (I : Block) (hn : 0 < n) (hc : 0 < c) (ha : 0 < A)
    (pack : n ≤ 512 * lengthAt n c A * B) (budget : Within n c A q)
    (hard : ∀ t, Builds I.S t 0 I.F → 2^(lengthAt n c A / c) < t)
    (projection : 2^q ≤ B → ∃ p : (copies I q).X → X,
      Pulls p S (copies I q).S ∧ ∀ x, F (p x) = (copies I q).F x)
    {j : Nat} (program : Builds S s j F) (hj : j ≤ q) : n^A < s := by
  obtain ⟨p, pull, correct⟩ := projection (capacity hn hc budget pack)
  have hw : Covers p (fun _ => True) S (copies I q).S :=
    fun a h => ⟨_, pull a h, fun _ _ => rfl⟩
  obtain ⟨g, hg, eq⟩ := simulate program hw
  have eg : g = (copies I q).F := funext fun x => (eq x trivial).trans (correct x)
  rw [eg] at hg
  obtain ⟨t, le, ht⟩ := extract I q hg hj
  exact Nat.lt_of_lt_of_le (Nat.lt_trans (largeSeed n hc ha) (hard t ht)) le

#print axioms capacity
#print axioms largeSeed
#print axioms transfer

end NativeCheck
