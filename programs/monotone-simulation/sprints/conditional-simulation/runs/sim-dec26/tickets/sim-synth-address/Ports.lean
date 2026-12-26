import Std

namespace Ports

-- N pairs of points on the chain. 'weak' and 'drop' are the implications
-- of lexicographic transcript monotonicity and a strict output fall.
theorem saturation (N : Nat) (w : Nat → Nat)
    (weak : ∀ i, i < N → w (2*i) ≤ w (2*i+1))
    (drop : ∀ i, i+1 < N → w (2*i+1) < w (2*(i+1)))
    (cap : ∀ t, t < 2*N → w t < N) (i : Nat) (hi : i < N) :
    w (2*i) = i ∧ w (2*i+1) = i := by
  have low : ∀ a, a < N → a ≤ w (2*a) := by
    intro a
    induction a with
    | zero => intro; omega
    | succ a ih =>
      intro h
      have := weak a (by omega)
      have := drop a h
      specialize ih (by omega)
      omega
  have high : ∀ t, i+t < N → w (2*i+1) + t ≤ w (2*(i+t)+1) := by
    intro t
    induction t with
    | zero => simp
    | succ t ih =>
      intro h
      have hs := drop (i+t) h
      have hw := weak (i+t+1) h
      specialize ih (by omega)
      exact Nat.le_trans (Nat.succ_le_succ ih) (Nat.le_trans hs hw)
  have := high (N-1-i) (by omega)
  have := low i hi
  have := weak i hi
  have := cap (2*(i+(N-1-i))+1) (by omega)
  omega

-- A paid gate with address z returns [h + z >= R-1].
-- At a required vertical step, the left rank is h-1 and the right rank h.
def left (R h z : Nat) : Bool := decide (R ≤ h + z)
def right (R h z : Nat) : Bool := decide (R ≤ h + z + 1)

theorem hit (R h n : Nat) (a b : Nat → Nat)
    (same : ∀ k, k < n → (∀ l, l < k → left R h (a l) = right R h (b l)) → a k = b k)
    (diff : ∃ k, k < n ∧ left R h (a k) ≠ right R h (b k)) :
    ∃ k, k < n ∧ h + b k + 1 = R := by
  by_cases ok : ∃ k, k < n ∧ h + b k + 1 = R
  · exact ok
  have all : ∀ k, k < n → left R h (a k) = right R h (b k) := by
    intro k
    induction k using Nat.strongRecOn with
    | ind k ih =>
      intro hk
      have neq : h + b k + 1 ≠ R := fun bad => ok ⟨k, hk, bad⟩
      rw [same k hk (fun l lt => ih l lt (by omega))]
      simp only [left, right, decide_eq_decide]
      omega
  obtain ⟨k, hk, bad⟩ := diff
  exact (bad (all k hk)).elim

private theorem pigeon (m n : Nat) (c : Nat → Nat)
    (bound : ∀ i, i < m → c i < n)
    (distinct : ∀ i j, i < j → j < m → c i ≠ c j) : m ≤ n := by
  induction m generalizing n c with
  | zero => omega
  | succ m ih =>
    have last := bound m (by omega)
    let compress := fun i => if c i = n-1 then c m else c i
    have inside : ∀ i, i < m → compress i < n-1 := by
      intro i hi
      have := distinct i m hi (by omega)
      have := bound i (by omega)
      dsimp [compress]
      split <;> omega
    have fresh : ∀ i j, i < j → j < m → compress i ≠ compress j := by
      intro i j lt hj
      have := distinct i j lt (by omega)
      have := distinct i m (by omega) (by omega)
      have := distinct j m hj (by omega)
      dsimp [compress]
      split <;> split <;> omega
    have := ih (n-1) compress inside fresh
    omega

-- m selected drops in chain order. n total paid gates, stop i of them
-- preceding the first differing NOT at drop i. The hypotheses refer only
-- to evaluations on this chain, not a commitment to a particular decoder.
theorem price (m n R : Nat) (h stop : Nat → Nat) (a b : Nat → Nat → Nat)
    (count : ∀ i, i < m → stop i ≤ n)
    (rise : ∀ i j, i < j → j < m → h i < h j)
    (grow : ∀ i j, i < j → j < m → ∀ k, k < stop i → b i k ≤ b j k)
    (same : ∀ i, i < m → ∀ k, k < stop i →
      (∀ l, l < k → left R (h i) (a i l) = right R (h i) (b i l)) → a i k = b i k)
    (diff : ∀ i, i < m → ∃ k, k < stop i ∧ left R (h i) (a i k) ≠ right R (h i) (b i k)) :
    m ≤ n := by
  have ex : ∀ i, ∃ k, i < m → k < stop i ∧ h i + b i k + 1 = R := by
    intro i
    by_cases hi : i < m
    · obtain ⟨k, hk⟩ := hit R (h i) (stop i) (a i) (b i) (same i hi) (diff i hi)
      exact ⟨k, fun _ => hk⟩
    · exact ⟨0, fun bad => (hi bad).elim⟩
  let c := fun i => Classical.choose (ex i)
  have hc : ∀ i, i < m → c i < stop i ∧ h i + b i (c i) + 1 = R :=
    fun i => Classical.choose_spec (ex i)
  apply pigeon m n c
  · intro i hi
    exact Nat.lt_of_lt_of_le (hc i hi).1 (count i hi)
  · intro i j lt hj clash
    obtain ⟨hi, e1⟩ := hc i (by omega)
    have e2 := (hc j hj).2
    rw [← clash] at e2
    have := grow i j lt hj (c i) hi
    have := rise i j lt hj
    omega

#print axioms saturation
#print axioms hit
#print axioms price
end Ports
