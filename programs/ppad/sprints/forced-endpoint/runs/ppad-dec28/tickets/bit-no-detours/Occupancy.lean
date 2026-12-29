import Std

/- On an ordinary mutual edge, the predecessor reads the same length
   one position ahead. At U its exceptional rule is only for P(U)=U:
   no forward step targets U. -/
namespace Occupancy

variable {I : Type} (next prev : I → I)

def interval (x : I → Bool) : Nat → I → Bool
  | 0, i => x i
  | k+1, i => x i || interval x k (next i)

def walk (i : I) : Nat → I
  | 0 => i
  | k+1 => walk (next i) k

theorem hit (x : I → Bool) (k : Nat) (i : I) :
    interval next x k i = true ↔ ∃ n ≤ k, x (walk next i n) = true := by
  induction k generalizing i with
  | zero => simp [interval, walk]
  | succ k ih =>
    rw [interval, Bool.or_eq_true, ih]
    constructor
    · rintro (h | ⟨n, hn, h⟩)
      · exact ⟨0, Nat.zero_le _, h⟩
      · exact ⟨n+1, Nat.succ_le_succ hn, h⟩
    · rintro ⟨n, hn, h⟩
      cases n with
      | zero => exact .inl h
      | succ n => exact .inr ⟨n, Nat.le_of_succ_le_succ hn, h⟩

def laws (x : I → Bool) (a b : Nat → I → Bool) (k : Nat) :=
  (∀ i, b 0 i = x (prev i)) ∧
  (∀ r, r < k → ∀ i, b (r+1) i = (a 0 (prev i) || a r i)) ∧
  (∀ r, r ≤ k → ∀ i, a r i = b r (next i))

-- All fields at both ends are forced, even if all activities vanish.
theorem exact (pn : ∀ i, prev (next i) = i) (np : ∀ i, next (prev i) = i)
    (x : I → Bool) (a b : Nat → I → Bool) (k : Nat) :
    laws next prev x a b k ↔
    (∀ r ≤ k, ∀ i, a r i = interval next x r i) ∧
    (∀ r ≤ k, ∀ i, b r i = interval next x r (prev i)) := by
  constructor
  · rintro ⟨base, grow, copy⟩
    have left : ∀ r ≤ k, ∀ i, a r i = interval next x r i := by
      intro r
      induction r with
      | zero =>
        intro h i
        rw [copy 0 h, base, pn, interval]
      | succ r ih =>
        intro h i
        rw [copy _ h, grow r h, pn, ih (by omega), copy 0 (by omega), base, pn,
          interval]
    refine ⟨left, ?_⟩
    intro r hr i
    rw [← left r hr, copy r hr, np]
  · rintro ⟨left, right⟩
    refine ⟨fun i => ?_, fun r hr i => ?_, fun r hr i => ?_⟩
    · rw [right 0 (by omega), interval]
    · rw [right _ hr, left 0 (by omega), left r (by omega), interval, interval, np]
    · rw [left _ hr, right _ hr, pn]

theorem pass_iff (pn : ∀ i, prev (next i) = i) (np : ∀ i, next (prev i) = i)
    (x : I → Bool) (a b : Nat → I → Bool) (k : Nat)
    (h : laws next prev x a b k)
    (cover : ∀ i j : I, ∃ n ≤ k, walk next i n = j) (i : I) :
    (a k i = true ∧ b k i = true) ↔ ∃ j, x j = true := by
  obtain ⟨l,r⟩ := (exact next prev pn np x a b k).mp h
  rw [l k (by omega), r k (by omega), hit, hit]
  constructor
  · rintro ⟨⟨n,_,h⟩,_⟩
    exact ⟨_,h⟩
  · rintro ⟨j,hj⟩
    have aux (s : I) : ∃ n ≤ k, x (walk next s n) = true := by
      obtain ⟨n,hn,e⟩ := cover s j
      exact ⟨n,hn,by rw [e,hj]⟩
    exact ⟨aux i, aux (prev i)⟩

#print axioms hit
#print axioms exact
#print axioms pass_iff
end Occupancy
