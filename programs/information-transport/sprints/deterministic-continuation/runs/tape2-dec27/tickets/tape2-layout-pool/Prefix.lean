import Mathlib.Tactic.Ring

namespace PoolPrefix

/-- A binary tree of uniform depth, indexed by the number of allowed leaves. -/
inductive Tree : ℕ → ℕ → Type
  | leaf (e : ℕ) (bit : e ≤ 1) : Tree 0 e
  | fork {n x y : ℕ} (l : Tree n x) (r : Tree n y) : Tree (n+1) (x+y)

/-- k counts ALL leaves below the disjoint first-hit prefixes, including
    leaves that are not themselves allowed. The weight a doubles per edge. -/
inductive Stop (b : ℕ) : {n c : ℕ} → Tree n c → ℕ → ℕ → Prop
  | hit {n c a : ℕ} {t : Tree n c}
      (lo : b ≤ a*c) (hi : a*c < 2*b) :
      Stop b t a (2^n)
  | miss {a : ℕ} (h : 0 ≤ 1) (below : a*0 < b) :
      Stop b (.leaf 0 h) a 0
  | children {m x y a k j : ℕ} {l : Tree m x} {r : Tree m y}
      (below : a*(x+y) < b) (left : Stop b l (2*a) k)
      (right : Stop b r (2*a) j) :
      Stop b (.fork l r) a (k+j)

theorem threshold {n c : ℕ} (t : Tree n c) (a b : ℕ)
    (small : a*c < 2*b) (full : b ≤ a * 2^n) :
    ∃ k, Stop b t a k := by
  induction t generalizing a with
  | leaf e bit =>
    by_cases h : b ≤ a*e
    · exact ⟨_, .hit h small⟩
    · simp only [pow_zero, Nat.mul_one] at full
      have z : e = 0 := by
        by_contra hne
        have one : e = 1 := by omega
        simp [one, full] at h
      subst e
      exact ⟨_, .miss bit (Nat.lt_of_not_ge h)⟩
  | @fork m x y l r ihl ihr =>
    by_cases h : b ≤ a*(x+y)
    · exact ⟨_, .hit h small⟩
    · have low := Nat.lt_of_not_ge h
      have next : b ≤ (2*a) * 2^m := by
        rw [show 2*a*2^m = a*2^(m+1) by ring]
        exact full
      rw [Nat.mul_add] at low
      obtain ⟨k, hl⟩ := ihl (2*a) (by rw [Nat.mul_assoc]; omega) next
      obtain ⟨j, hr⟩ := ihr (2*a) (by rw [Nat.mul_assoc]; omega) next
      exact ⟨_, .children (Nat.lt_of_not_ge h) hl hr⟩

theorem volume {n c a b k : ℕ} {t : Tree n c} (cut : Stop b t a k) :
    a*c*2^n ≤ 2*b*k := by
  induction cut with
  | hit _ hi => exact Nat.mul_le_mul_right _ hi.le
  | miss => simp
  | @children m x y a u v l r _ _ _ left right =>
    calc
      _ = 2*a*x*2^m + 2*a*y*2^m := by ring
      _ ≤ 2*b*u + 2*b*v := Nat.add_le_add left right
      _ = _ := by ring

/-- For N allowed leaves at depth n and threshold N * 2^v, the
    probability of seeing a hit under fair bits is at least 2^(-v-1). -/
theorem fair {n N v : ℕ} (t : Tree n N) (live : 0 < N)
    (large : N * 2^v ≤ 2^n) :
    ∃ k, Stop (N * 2^v) t 1 k ∧ 2^n ≤ 2^(v+1)*k := by
  have lo : N ≤ N * 2^v := Nat.le_mul_of_pos_right _ (Nat.pow_pos (by decide))
  obtain ⟨k, cut⟩ := threshold t 1 (N*2^v) (by omega) (by simpa using large)
  refine ⟨k, cut, Nat.le_of_mul_le_mul_left ?_ live⟩
  calc
    _ = 1*N*2^n := by ring
    _ ≤ 2*(N*2^v)*k := volume cut
    _ = _ := by ring

#print axioms threshold
#print axioms volume
#print axioms fair
end PoolPrefix
