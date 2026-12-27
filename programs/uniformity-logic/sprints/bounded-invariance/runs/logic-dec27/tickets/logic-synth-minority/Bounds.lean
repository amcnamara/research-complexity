import Std

namespace Minority

/-- The post-cutoff table may vary with h. Its entries concern all large sizes. -/
theorem inclusive (valid : Nat → Nat → Prop) (f : Nat → Nat) (K B N : Nat)
    (table : Nat → Prop)
    (weaken : ∀ n h k, h ≤ k → valid n k → valid n h)
    (compress : ∀ n, 0 < n → valid n K → ∃ v, 0 < v ∧ v ≤ B ∧ valid v K)
    (cheap : ∀ v, 0 < v → v ≤ B → f v ≤ K)
    (stable : ∀ n h, B < n → h < K → (valid n h ↔ table h)) :
    (∃ n, 0 < n ∧ n ≤ N ∧ valid n (f n)) ↔
      (∃ n, 0 < n ∧ n ≤ min N B ∧ valid n (f n)) ∨
      (∃ n, B < n ∧ n ≤ N ∧ f n < K ∧ table (f n)) := by
  constructor
  · rintro ⟨n, hn, hN, hv⟩
    by_cases early : n ≤ B
    · exact .inl ⟨n, hn, by omega, hv⟩
    by_cases low : f n < K
    · exact .inr ⟨n, by omega, hN, low, (stable n _ (by omega) low).mp hv⟩
    obtain ⟨v, pos, small, good⟩ := compress n hn (weaken n K _ (by omega) hv)
    exact .inl ⟨v, pos, by omega, weaken v _ K (cheap v pos small) good⟩
  · rintro (⟨n, hn, lim, hv⟩ | ⟨n, late, lim, low, entry⟩)
    · exact ⟨n, hn, by omega, hv⟩
    · exact ⟨n, by omega, lim, (stable n _ late low).mpr entry⟩

/-- A one-sided preliminary test can trigger a bounded exact scan.
    The total number of sizes scanned is bounded for each fixed predicate. -/
theorem rounded (hit possible : Nat → Prop)
    (complete : ∀ n, (∃ j, 0 < j ∧ j ≤ n ∧ hit j) → possible n)
    (sound : ∀ n, possible n → ∃ j, 0 < j ∧ hit j) :
    ∃ cap, ∀ n,
      (∃ j, 0 < j ∧ j ≤ n ∧ hit j) ↔
        (possible n ∧ ∃ j, 0 < j ∧ j ≤ min n cap ∧ hit j) := by
  by_cases any : ∃ j, 0 < j ∧ hit j
  · obtain ⟨c, hc, yes⟩ := any
    refine ⟨c, ?_⟩
    intro n
    constructor
    · intro h
      refine ⟨complete n h, ?_⟩
      obtain ⟨j, pos, lim, ok⟩ := h
      by_cases short : j ≤ c
      · exact ⟨j, pos, by omega, ok⟩
      · exact ⟨c, hc, by omega, yes⟩
    · rintro ⟨_, j, pos, lim, ok⟩
      exact ⟨j, pos, by omega, ok⟩
  · refine ⟨0, ?_⟩
    intro n
    constructor
    · intro h
      exact (any (sound n (complete n h))).elim
    · rintro ⟨possibleN, _⟩
      exact (any (sound n possibleN)).elim

#print axioms inclusive
#print axioms rounded

end Minority
