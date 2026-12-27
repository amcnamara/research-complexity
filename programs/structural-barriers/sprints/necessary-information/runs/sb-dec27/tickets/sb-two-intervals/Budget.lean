import Intervals

/-!
Time increases from zero. A window longer than the number of address
wires contains a table read. Two such windows ending at address gates
leave only address reads. We only use hypotheses on actual inputs.
-/

namespace FullRead.Machine
variable {n : ℕ} {S : Type} (M : Machine n S)

theorem changes_mono (z : Input n) {p q : ℕ} (h : p ≤ q) :
    M.changes z p ≤ M.changes z q := by
  induction q,h using Nat.le_induction with
  | base => exact le_rfl
  | succ q _ ih => rw [changes]; omega

theorem next_run (z : Input n) {p q : ℕ} (h : p ≤ q)
    (left : M.address z p) (right : ¬M.address z q) :
    M.changes z p < M.changes z q := by
  induction q,h using Nat.le_induction with
  | base => exact False.elim (right left)
  | succ q le ih =>
    by_cases last : M.address z q
    · have step := M.changes_mono z le
      rw [changes,if_pos ⟨last,right⟩]
      omega
    · have := ih last
      rw [changes]
      omega

theorem has_table (fresh : M.Fresh) (z : Input n) {p q : ℕ}
    (long : p + (2*n+1) ≤ q) (endAt : q ≤ len n) :
    ∃ i, p ≤ i ∧ i < q ∧ ¬M.address z i := by
  by_contra! no
  have growth (k : ℕ) (lo : p ≤ k) (hi : k ≤ q) :
      k ≤ p + used (M.past z k) := by
    induction k,lo using Nat.le_induction with
    | base => omega
    | succ k le ih =>
      have lt : k < len n := by omega
      have addr : (M.wire k (M.run z k)).isLeft := by
        simpa [address,lt] using no k le hi
      have prev := ih (by omega)
      rw [past,used_insert (fresh z k lt),if_pos addr]
      omega
  have := growth q (by omega) le_rfl
  have := used_le (M.past z q)
  omega

def cut (n t : ℕ) := min (len n) (t + (2*n+1))

/-- The exit may be terminal. Otherwise it names an address. -/
def Exit (z : Input n) (t u : ℕ) : Prop :=
  cut n t ≤ u ∧ u ≤ len n ∧ (u = len n ∨ M.address z u)

theorem past_two (fresh : M.Fresh) (cap : M.Capped 2) (z : Input n)
    {p q t : ℕ} (first : M.Exit z 0 p) (second : M.Exit z p q)
    (lo : q ≤ t) (hi : t < len n) : M.address z t := by
  by_contra tab
  obtain ⟨c1,_,a1⟩ := first
  obtain ⟨c2,_,a2⟩ := second
  unfold cut at c1 c2
  have b : M.address z p := a1.resolve_left (by omega)
  have c : M.address z q := a2.resolve_left (by omega)
  obtain ⟨i,_,ip,vi⟩ := M.has_table fresh z (p := 0) (q := p) (by omega) (by omega)
  obtain ⟨j,pj,jq,vj⟩ := M.has_table fresh z (p := p) (q := q) (by omega) (by omega)
  have a := M.changes_mono z ip.le
  have d := M.next_run z pj b vj
  have e := M.changes_mono z jq.le
  have f := M.next_run z lo c tab
  have g := M.changes_mono z (show t ≤ len n - 1 by omega)
  have h := cap z
  unfold intervals at h
  split at h
  · rename_i beginAt
    have := M.next_run z (Nat.zero_le i) beginAt vi
    omega
  · omega

#print axioms past_two
end FullRead.Machine
