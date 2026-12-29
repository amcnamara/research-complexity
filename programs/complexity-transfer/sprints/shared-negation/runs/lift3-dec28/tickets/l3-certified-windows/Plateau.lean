import Mathlib.Data.Finset.Card
import Mathlib.Data.Finset.Range
import Mathlib.Order.Monotone.Basic

/- At one prefix length, an unstable choice consumes a fresh positive
   setting and strictly decreases the remaining change budget. The state
   preorder records all the frozen settings, without assuming the same
   block at different prefix lengths. -/
namespace CertifiedTails
open Finset

variable {S : Type} [Preorder S]

theorem stabilize (good : ℕ → S → Prop) (fuel : S → ℕ)
    (step : ∀ i x, ¬ good i x → ∃ y, y ≤ x ∧ fuel y < fuel x)
    (i : ℕ) (x : S) : ∃ y, y ≤ x ∧ good i y := by
  suffices ∀ n z, fuel z ≤ n → ∃ y, y ≤ z ∧ good i y from this _ x le_rfl
  intro n
  induction n with
  | zero =>
    intro z hz
    by_cases h : good i z
    · exact ⟨z, le_rfl, h⟩
    · obtain ⟨y, _, hy⟩ := step i z h
      omega
  | succ n ih =>
    intro z hz
    by_cases h : good i z
    · exact ⟨z, le_rfl, h⟩
    · obtain ⟨y, yle, hy⟩ := step i z h
      obtain ⟨a, ale, ha⟩ := ih y (by omega)
      exact ⟨a, ale.trans yle, ha⟩

/-- Increasing in the padding index, since the construction runs downwards. -/
theorem chooseAll (good : ℕ → S → Prop)
    (sat : ∀ i x, ∃ y, y ≤ x ∧ good i y)
    (n : ℕ) (x : S) :
    ∃ f : ℕ → S, Monotone f ∧ (∀ i, f i ≤ x) ∧ ∀ i ≤ n, good i (f i) := by
  induction n generalizing x with
  | zero =>
    obtain ⟨y, hy, g⟩ := sat 0 x
    exact ⟨fun _ => y, fun _ _ _ => le_rfl, fun _ => hy, fun i hi => by
      have : i = 0 := by omega
      subst i
      exact g⟩
  | succ n ih =>
    obtain ⟨y, hy, gy⟩ := sat (n+1) x
    obtain ⟨f, mon, bound, g⟩ := ih y
    refine ⟨fun i => if i ≤ n then f i else y, ?_, ?_, ?_⟩
    · intro i j hij
      dsimp
      split <;> split
      · exact mon hij
      · exact bound _
      · omega
      · exact le_rfl
    · intro i
      dsimp
      split
      · exact (bound i).trans hy
      · exact hy
    · intro i hi
      dsimp
      split
      · next h => exact g i h
      · next h =>
          have : i = n + 1 := by omega
          subst i
          exact gy

abbrev Interval := ℕ × ℕ
def Contains (I : Interval) (c : ℕ) : Prop := I.1 < c ∧ c ≤ I.2

/-- No loss per block. The separation hypothesis concerns all two-sided
    extremal comparisons at a gap, even after changing a frozen top. -/
theorem pack (hard : Interval → Prop) (good : ℕ → S → Prop)
    (I : ℕ → S → Interval)
    (cert : ∀ i x, good i x → hard (I i x) ∧ (I i x).1 < (I i x).2)
    (d : ℕ) (pos : 0 < d)
    (order : ∀ i j x y, i + d ≤ j → x ≤ y → good i x → good j y →
      (I i x).2 ≤ (I j y).1)
    (sat : ∀ i x, ∃ y, y ≤ x ∧ good i y)
    (N : ℕ) (top : S) :
    ∃ A : Finset Interval, A.card = N/d + 1 ∧ (∀ z ∈ A, hard z) ∧
      (∀ z ∈ A, ∀ z' ∈ A, ∀ c, Contains z c → Contains z' c → z = z') := by
  obtain ⟨f, mon, _, gf⟩ := chooseAll good sat N top
  let T := range (N/d + 1)
  let F := fun i => I (i*d) (f (i*d))
  have valid : ∀ i ∈ T, good (i*d) (f (i*d)) := by
    intro i hi
    apply gf
    exact (Nat.le_div_iff_mul_le pos).mp (Nat.le_of_lt_succ (mem_range.mp hi))
  have strict : ∀ i ∈ T, (F i).1 < (F i).2 := fun i hi => (cert _ _ (valid i hi)).2
  have sep : ∀ i ∈ T, ∀ j ∈ T, i < j → (F i).2 ≤ (F j).1 := by
    intro i hi j hj lt
    have h : i*d + d ≤ j*d := by
      rw [← Nat.succ_mul]
      exact Nat.mul_le_mul_right _ lt
    exact order _ _ _ _ h (mon (by omega)) (valid i hi) (valid j hj)
  have eq : ∀ i ∈ T, ∀ j ∈ T, ∀ c, Contains (F i) c → Contains (F j) c → i = j := by
    intro i hi j hj c a b
    unfold Contains at a b
    rcases lt_trichotomy i j with lt|e|gt
    · have := sep i hi j hj lt
      omega
    · exact e
    · have := sep j hj i hi gt
      omega
  refine ⟨T.image F, ?_, ?_, ?_⟩
  · have inj : Set.InjOn F T := by
      intro i hi j hj he
      have hit : Contains (F i) (F i).2 := ⟨strict i hi, le_rfl⟩
      exact eq i hi j hj _ hit (he ▸ hit : Contains (F j) (F i).2)
    rw [card_image_of_injOn inj, card_range]
  · intro z hz
    obtain ⟨i, hi, rfl⟩ := mem_image.mp hz
    exact (cert _ _ (valid i hi)).1
  · intro z hz z' hz' c a b
    obtain ⟨i, hi, rfl⟩ := mem_image.mp hz
    obtain ⟨j, hj, rfl⟩ := mem_image.mp hz'
    exact congrArg F (eq _ hi _ hj _ a b)

#print axioms stabilize
#print axioms chooseAll
#print axioms pack
end CertifiedTails
