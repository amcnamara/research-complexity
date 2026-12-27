import PinnedCounts

/-!
Full predictions with many positive rows. Apply the pinned unweighted
count to pairs of bit vectors and payloads. Then charge each bit vector
under the biased law. The true label has multiplicity F and the false
label has multiplicity B in the common integer denominator.
-/
namespace Census
open ExactCount

def ones (x : List Bool) : Nat := (x.filter id).length

def mass (F B n : Nat) (x : Data) :=
  F^(ones x.1) * B^(n - ones x.1)

theorem codeLength (b : Nat → Bool) (n : Nat) : (code b n).length = n := by
  induction n with
  | zero => rfl
  | succ n ih => simp [code, ih]

theorem individual {n u : Nat} (F B : Nat) (x : Data)
    (length : x.1.length = n) (many : u ≤ ones x.1) :
    mass F B n x ≤ F^u * (F+B)^(n-u) := by
  have h : ones x.1 ≤ n := by
    unfold ones
    rw [← length]
    exact List.length_filter_le _ _
  let a := ones x.1
  have ha : a = ones x.1 := rfl
  have sum : n-u = (a-u)+(n-a) := by omega
  unfold mass
  rw [← ha, sum, Nat.pow_add, ← Nat.mul_assoc]
  apply Nat.mul_le_mul
  · calc
      F^a = F^u * F^(a-u) := by rw [← Nat.pow_add, Nat.add_sub_of_le many]
      _ ≤ _ := Nat.mul_le_mul_left _ (Nat.pow_le_pow_left (by omega) _)
  · exact Nat.pow_le_pow_left (by omega) _

theorem total {n u : Nat} (F B : Nat) (xs : List Data)
    (bounds : ∀ x ∈ xs, x.1.length = n ∧ u ≤ ones x.1) :
    (xs.map (mass F B n)).sum ≤ xs.length * (F^u * (F+B)^(n-u)) := by
  induction xs with
  | nil => simp
  | cons x xs ih =>
    have head := bounds x (by simp)
    rw [List.map_cons, List.sum_cons, List.length_cons, Nat.succ_mul, Nat.add_comm]
    exact Nat.add_le_add (ih (fun y hy => bounds y (List.mem_cons.mpr (.inr hy))))
      (individual F B _ head.1 head.2)

/-- For n rows and u required positives the success probability is at most
2^s (F/(F+B))^u (1+1/R)^q after division by ((F+B)R)^n and R^q. -/
theorem full {n q s : Nat} (F B R u : Nat) (ts : List (Tree n q))
    (limit : ts.length ≤ 2^s) (xs : List Data) (one : xs.Nodup)
    (many : ∀ x ∈ xs, u ≤ ones x.1)
    (ok : ∀ x ∈ xs, ∃ (b : Nat → Bool) (p : Nat → Nat),
      x = (code b n, code p n) ∧ (∀ i, i < n → p i < R) ∧
      ∃ t ∈ ts, agrees n (run b p t) b ∧ free (run b p t) n ≤ 0) :
    (xs.map (mass F B n)).sum * R^q ≤
      (2^s * (R^n * (R+1)^q)) * (F^u * (F+B)^(n-u)) := by
  have count := successes R 0 ts limit xs one ok
  rw [Nat.pow_zero, Nat.one_mul] at count
  have h : ∀ x ∈ xs, x.1.length = n ∧ u ≤ ones x.1 := by
    intro x hx
    refine ⟨?_, many x hx⟩
    obtain ⟨b,p,rfl,_⟩ := ok x hx
    exact codeLength b n
  refine Nat.le_trans (Nat.mul_le_mul_right _ (total F B xs h)) ?_
  rw [Nat.mul_right_comm]
  exact Nat.mul_le_mul_right _ count

#print axioms full
end Census
