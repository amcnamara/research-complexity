import Mathlib.Data.Nat.Basic

namespace JoinedWeights.Grid

def grid (n g q : ℕ) : Prop := g ∣ q ∧ q ≤ n

theorem roundDown (n g x : ℕ) (hg : 0 < g) (hx : x ≤ n) :
    ∃ q, grid n g q ∧ q ≤ x ∧ x < q+g := by
  have h := Nat.mod_add_div x g
  have t := Nat.mod_lt x hg
  exact ⟨g*(x/g),⟨⟨x/g,rfl⟩,by omega⟩,by omega,by omega⟩

/-- No rank monotonicity in the guesses is assumed. -/
def guard (n R g q : ℕ) (hit : ℕ → Prop) : Prop :=
  ¬ ∃ u, grid n g u ∧ q ≤ u ∧ R+u+2*g ≤ 2*n ∧ hit (R+u+2*g)

def decides (n R g : ℕ) (hit target : ℕ → Prop) : Prop :=
  ∃ q, grid n g q ∧ guard n R g q hit ∧ target q

variable {n R g y r : ℕ} {hit target : ℕ → Prop}

/-- The last required nonzero hit lies inside the implemented suffix. -/
theorem suffix (hg : 0 < g) (rank : R ≤ n) (q : ℕ) (gq : grid n g q)
    (large : R+q+3*g ≤ R+n-r) :
    ∃ u, grid n g u ∧ q ≤ u ∧ R+u+2*g ≤ 2*n ∧
      R+u+2*g+g ≤ R+n-r ∧ R+n-r < R+u+2*g+2*g := by
  obtain ⟨u,gu,hu,uu⟩ := roundDown n g (n-r-3*g) hg (by omega)
  have qu : q ≤ u := by
    obtain ⟨i,hi⟩ := gq.1
    obtain ⟨k,hk⟩ := gu.1
    rcases le_or_gt i k with le | gt
    · rw [hi,hk]
      exact Nat.mul_le_mul_left g le
    · have gap := Nat.mul_le_mul_left g (Nat.succ_le_of_lt gt)
      rw [Nat.mul_succ,← hk,← hi] at gap
      omega
  exact ⟨u,gu,qu,by omega,by omega,by omega⟩

/-- Positive case. Only one certified target guess is needed. -/
theorem accept (hg : 0 < g) (low : n ≤ y) (high : y < n+g) (rank : r ≤ y)
    (clear : ∀ u, grid n g u → ∀ j, j = R+u+2*g → j ≤ 2*n → R+n-r+g ≤ j → ¬hit j)
    (yes : ∀ q, grid n g q → (q-g = 0 ∨ q-g+g ≤ y-r) →
      y-r-(q-g) < 3*g → target q) :
    decides n R g hit target := by
  obtain ⟨q,gq,hq,uq⟩ := roundDown n g (n-r) hg (by omega)
  refine ⟨q,gq,?_,yes q gq (by omega) (by omega)⟩
  rintro ⟨u,gu,qu,le,h⟩
  exact clear u gu _ rfl le (by omega) h

/-- Negative case. The target must reject in the entire guard gap. -/
theorem reject (hg : 0 < g) (rank : R ≤ n) (high : y < n+g)
    (block : ∀ u, grid n g u → ∀ j, j = R+u+2*g → j ≤ 2*n → j+g ≤ R+n-r → R+n-r < j+2*g → hit j)
    (no : ∀ q, grid n g q → y-r-(q-g) < 5*g → ¬target q) :
    ¬decides n R g hit target := by
  rintro ⟨q,gq,ok,t⟩
  by_cases large : R+q+3*g ≤ R+n-r
  · obtain ⟨u,gu,qu,le,l,h⟩ := suffix hg rank q gq large
    exact ok ⟨u,gu,qu,le,block u gu _ rfl le l h⟩
  · exact no q gq (by omega) t

#print axioms roundDown
#print axioms suffix
#print axioms accept
#print axioms reject

end JoinedWeights.Grid
