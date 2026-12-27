import Std

/- Hour seven. A n is the largest attainable minority on n vertices.
   R v h is a reusable certificate of h starts of each sign at size v.
   The graph interpretation and its quantitative bound are hypotheses. -/
namespace MinorityDips

variable (A B : Nat → Nat) (R : Nat → Nat → Prop)
  (shrink : ∀ h n, B h < n → h ≤ A n →
    ∃ v, 0 < v ∧ v ≤ B h ∧ R v h)
  (grow : ∀ v h, R v h → ∀ m, v ≤ m → h ≤ A m)
  (mono : ∀ i j, i ≤ j → B i ≤ B j)

include shrink grow mono

theorem transport (k m n : Nat) (hm : B k < m) (hn : B k < n) :
    min k (A m) ≤ A n := by
  let h := min k (A m)
  have hh : h ≤ k := Nat.min_le_left _ _
  have bound := mono h k hh
  obtain ⟨v, _, hv, cert⟩ :=
    shrink h m (Nat.lt_of_le_of_lt bound hm) (Nat.min_le_right _ _)
  exact grow v h cert n (by omega)

theorem capped (k m n : Nat) (hm : B k < m) (hn : B k < n) :
    min k (A m) = min k (A n) := by
  have := transport A B R shrink grow mono k m n hm hn
  have := transport A B R shrink grow mono k n m hn hm
  omega

theorem constantTail (k s : Nat) (hs : B k < s) (miss : A s < k) :
    ∀ n, B k < n → A n = A s := by
  intro n hn
  have := capped A B R shrink grow mono k s n hs hn
  omega

/-- Either the maximum eventually stops changing, or every threshold
    is attained at every size strictly above its budget. -/
theorem alternatives :
    (∃ s, ∀ n ≥ s, A n = A s) ∨ ∀ k n, B k < n → k ≤ A n := by
  classical
  by_cases ok : ∀ k n, B k < n → k ≤ A n
  · exact .inr ok
  left
  apply Classical.byContradiction
  intro none
  apply ok
  intro k n hn
  by_cases small : A n < k
  · exact False.elim (none ⟨n, fun m hm =>
      constantTail A B R shrink grow mono k n hn small m (by omega)⟩)
  · omega

/-- One dip suffices. There is no assumed bound on earlier values of f.
    The right-hand scan compares thresholds with the maximum at s. -/
theorem oneDip (f : Nat → Nat) (s N : Nat) (hs : B (f s) < s) :
    (∃ n, 0 < n ∧ n ≤ N ∧ f n ≤ A n) ↔
    (∃ n, 0 < n ∧ n ≤ min N s ∧ f n ≤ A n) ∨
    (∃ n, s < n ∧ n ≤ N ∧ f n ≤ A s) := by
  constructor
  · rintro ⟨n, hn, hN, hit⟩
    by_cases early : n ≤ s
    · exact .inl ⟨n, hn, by omega, hit⟩
    by_cases atS : f s ≤ A s
    · exact .inl ⟨s, by omega, by omega, atS⟩
    have eq := constantTail A B R shrink grow mono (f s) s hs
      (by omega) n (by omega)
    exact .inr ⟨n, by omega, hN, by omega⟩
  · rintro (⟨n, hn, hN, hit⟩ | ⟨n, hn, hN, hit⟩)
    · exact ⟨n, hn, by omega, hit⟩
    by_cases atS : f s ≤ A s
    · exact ⟨s, by omega, by omega, atS⟩
    have eq := constantTail A B R shrink grow mono (f s) s hs
      (by omega) n (by omega)
    exact ⟨n, by omega, hN, by omega⟩

#print axioms capped
#print axioms constantTail
#print axioms alternatives
#print axioms oneDip
end MinorityDips
