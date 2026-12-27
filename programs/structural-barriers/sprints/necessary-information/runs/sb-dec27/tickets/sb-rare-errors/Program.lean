import Lines
import Coverage

/-! Join the checks for each input to the table order with a redirected
representative. The proof uses the address encoding as a parameter. The
compilation of the scan and flags into binary gates is in upper.md. -/

namespace Rare
open Finset
open scoped Classical
noncomputable section

variable {K X Y : Type} [Field K] [Fintype K] [Fintype X] [Fintype Y]
abbrev Addr (K : Type) := Word (K × K)
abbrev Code (t : ℕ) (K X Y : Type) := Addr K ≃ (Fin (trials t) → X) × Y

structure Scheme (t : ℕ) (K X Y : Type) [Field K] [Fintype K] [Fintype X] [Fintype Y] where
  D : Finset K
  z : X
  code : K × K → Code t K X Y
  -- The tree needs only the bucket chosen by x and the second address.
  pick : K × K → ℕ → Addr K → Addr K
  allowed : ∀ r x i, first z (code r (pick r (first z (code r x).1) i)).1 = first z (code r x).1
  inside : ∀ r i, pick r (first z (code r i).1) i = i

namespace Scheme
variable {t : ℕ} (P : Scheme t K X Y)

def bucketId (r : K × K) (x : Addr K) := first P.z (P.code r x).1
def target (r : K × K) (x i : Addr K) := P.pick r (P.bucketId r x) i
def response (r : K × K) (x i : Addr K) (V : Addr K → Bool) :=
  if pass (sampled P.D r) (P.bucketId r) x i then V (P.target r x i) else false

theorem accuracy (x i : Addr K) (V : Addr K → Bool) :
    (univ.filter fun r => P.response r x i V ≠ (if x = i then V i else false)).card ≤ 1 := by
  have eq (r) : P.response r x i V = output (sampled P.D r) (P.bucketId r) x i V := by
    unfold response output
    split
    · rename_i h
      rw [target,h.1,show P.pick r (P.bucketId r i) i = i from P.inside r i]
    rfl
  simp only [eq]
  exact bad_seeds P.D P.bucketId x i V

theorem coverage (n : ℕ) (ht : 2 ≤ t) (le : t ≤ n) (bits : Fintype.card X = 2^t)
    (grid : Fintype.card (K × K) = n) (order : List (Addr K)) (nd : order.Nodup)
    (full : ∀ a, a ∈ order) (r : K × K) (x i : Addr K) :
    let reads := scan order (P.bucketId r) (P.target r x i)
    reads.Nodup ∧ i ∈ reads ∧ 2^n+1 ≤ reads.length + 2^(n-t) := by
  have hit : P.bucketId r (P.target r x i) = P.bucketId r x := P.allowed r x i
  have keep : P.bucketId r i = P.bucketId r (P.target r x i) → P.target r x i = i := by
    rw [hit]
    intro h
    rw [target,← h]
    exact P.inside r i
  have total : Fintype.card (Addr K) = 2^n := by simp [Addr,Word,Fintype.card_fun,grid]
  obtain ⟨ok,real,len⟩ := once order _ _ _ nd full keep
  rw [total] at len
  exact ⟨ok,real,len.symm.trans_le (Nat.add_le_add_left
    (limit (P.code r) P.z _ ht le bits total) _)⟩

end Scheme

theorem cost (t : ℕ) (ht : 2 ≤ t) :
    let n := 2^(4*t)
    inventory n (width t) (trials t) ≤ 20*2^n+2 := by
  have s := space t ht
  exact gates _ _ _ s.2.1 s.2.2

#print axioms Scheme.accuracy
#print axioms Scheme.coverage
#print axioms cost
end
end Rare
