import Std

/- The first speaker supplies a list of first drops, with both
   neighboring words at each drop. The second sees their test bits.
   The number of initial successes is the sole feedback needed. -/
namespace Batch

variable {C : Nat → Nat} {b H : Nat}

inductive Gaps (C : Nat → Nat) (b H : Nat) : Nat → List Nat → Prop
  | stop (i : Nat) (hi : i ≤ H) (positive : 0 < C i)
      (endGap : C i < 2^b * C H) : Gaps C b H i []
  | step {i j : Nat} {ds : List Nat} (lt : i < j)
      (drop : 2^b * C j ≤ C i) (gap : C i < 2^b * C (j-1))
      (rest : Gaps C b H j ds) : Gaps C b H i (j::ds)

theorem packed {ds i} (g : Gaps C b H i ds) : 2^(ds.length*b) ≤ C i := by
  induction g with
  | stop i _ pos _ => simpa using pos
  | step _ drop _ _ ih =>
    rw [List.length_cons, Nat.succ_mul, Nat.add_comm, Nat.pow_add]
    exact Nat.le_trans (Nat.mul_le_mul_left _ ih) drop

def read (H i : Nat) : List Nat → Nat → Nat × Nat
  | [], _ => (i, H+1)
  | j::_, 0 => (i,j)
  | j::ds, k+1 => read H j ds k

def reply (test : Nat → Bool) : List Nat → Nat
  | [] => 0
  | j::ds => if test j then reply test ds + 1 else 0

theorem bracket {t i ds} (g : Gaps C b H i ds) (start : i ≤ t) (finish : t < H)
    (test : Nat → Bool) (exactTest : ∀ j ∈ ds, test j = true ↔ j ≤ t) :
    let k := reply test ds
    let w := read H i ds k
    k ≤ ds.length ∧ w.1 ≤ t ∧ t < w.2 ∧ C w.1 < 2^b * C (w.2-1) := by
  induction g with
  | stop i _ _ gap => simp [read,reply,start,gap,show t < H+1 by omega]
  | @step i j ds _ _ gap _ ih =>
    have h := exactTest j (by simp)
    by_cases e : test j = true
    · have good := ih (h.mp e) (fun x hx => exactTest x (by simp [hx]))
      simpa [reply,e,read] using good
    · have tj : t < j := Nat.lt_of_not_ge (fun he => e (h.mpr he))
      simp [reply,e,read,start,tj,gap]

#print axioms packed
#print axioms bracket
end Batch
