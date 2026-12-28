import Mathlib.Data.Nat.Find

/- All losses and bounds are multiplied by the same positive denominator
   on a finite block.  The two distance inequalities are hypotheses. -/
namespace BlockTrust
open scoped Classical

def trusted (bound : ℕ → ℕ) (dist : ℕ → ℕ → ℕ) (n : ℕ) : Prop :=
  ∀ m < n, dist m n ≤ 2 * bound m

noncomputable def select (bound : ℕ → ℕ) (dist : ℕ → ℕ → ℕ) (k : ℕ) : ℕ :=
  Nat.findGreatest (trusted bound dist) k

theorem finite (bound loss : ℕ → ℕ) (dist : ℕ → ℕ → ℕ)
    (k j : ℕ) (jk : j ≤ k)
    (decreasing : ∀ m < j, bound j ≤ bound m)
    (upper : ∀ m < j, dist m j ≤ loss m + loss j)
    (lower : ∀ n > j, n ≤ k → loss n ≤ dist j n + loss j)
    (accurate : ∀ m ≤ j, loss m ≤ bound m) :
    loss (select bound dist k) ≤ 3 * bound j := by
  have hj : trusted bound dist j := by
    intro m hm
    have := upper m hm
    have := decreasing m hm
    have := accurate m (by omega)
    have := accurate j (by omega)
    omega
  have hs : trusted bound dist (select bound dist k) :=
    Nat.findGreatest_spec jk hj
  have hle : j ≤ select bound dist k := Nat.le_findGreatest jk hj
  have hmax : select bound dist k ≤ k := Nat.findGreatest_le _
  have ok := accurate j (by omega)
  rcases Nat.eq_or_lt_of_le hle with eq | lt
  · rw [← eq]
    omega
  · have := hs j lt
    have := lower _ lt hmax
    omega

theorem commonOnset (ok : ℕ → ℕ → Prop) (j : ℕ)
    (each : ∀ i ≤ j, ∃ s, ∀ k ≥ s, ok i k) :
    ∃ s, ∀ k ≥ s, j ≤ k ∧ ∀ i ≤ j, ok i k := by
  induction j with
  | zero =>
    obtain ⟨s, hs⟩ := each 0 (by omega)
    refine ⟨s, fun k hk => ⟨by omega, ?_⟩⟩
    intro i hi
    have : i = 0 := by omega
    exact this ▸ hs k hk
  | succ j ih =>
    obtain ⟨s, hs⟩ := ih (fun i hi => each i (by omega))
    obtain ⟨t, ht⟩ := each (j+1) (by omega)
    refine ⟨max (max s t) (j+1), ?_⟩
    intro k hk
    refine ⟨by omega, ?_⟩
    intro i hi
    rcases Nat.eq_or_lt_of_le hi with eq | lt
    · exact eq ▸ ht k (by omega)
    · exact (hs k (by omega)).2 i (by omega)

theorem eventual (bound loss : ℕ → ℕ → ℕ) (dist : ℕ → ℕ → ℕ → ℕ)
    (decreasing : ∀ k m n, m < n → n ≤ k → bound k n ≤ bound k m)
    (upper : ∀ k m n, m < n → n ≤ k → dist k m n ≤ loss k m + loss k n)
    (lower : ∀ k m n, m < n → n ≤ k → loss k n ≤ dist k m n + loss k m)
    (each : ∀ i, ∃ s, ∀ k ≥ s, loss k i ≤ bound k i) (j : ℕ) :
    ∃ s, ∀ k ≥ s, loss k (select (bound k) (dist k) k) ≤ 3 * bound k j := by
  obtain ⟨s, hs⟩ := commonOnset (fun i k => loss k i ≤ bound k i) j (fun i _ => each i)
  refine ⟨s, ?_⟩
  intro k hk
  obtain ⟨jk, acc⟩ := hs k hk
  exact finite _ _ _ k j jk (fun m hm => decreasing k m j hm jk)
    (fun m hm => upper k m j hm jk) (fun n hn => lower k j n hn) acc

#print axioms finite
#print axioms commonOnset
#print axioms eventual
end BlockTrust
