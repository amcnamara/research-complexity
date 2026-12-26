import Std

namespace OrbitLevels

variable {X : Type}

-- The count is the number of orbits in the path, not the number of links.
-- The zero value is a default for unreachable vertices.
def path (f : X → Nat) (weak : X → X → Prop) : Nat → X → Prop
  | 0, _ => True
  | 1, x => f x = 1
  | j+2, x => ∃ y, path f weak (j+1) y ∧ f y ≠ f x ∧ weak y x

theorem pathParity {f : X → Nat} {weak : X → X → Prop} (bit : ∀ x, f x ≤ 1)
    {x : X} (j : Nat) (h : path f weak (j+1) x) : (j+1)%2 = f x := by
  induction j generalizing x with
  | zero =>
    rw [path] at h
    omega
  | succ j ih =>
    obtain ⟨y, p, ne, _⟩ := h
    have := ih p
    have := bit x
    omega

theorem lastTrue (test : Nat → Prop) (start : test 0) (t : Nat) :
    ∃ z, z ≤ t ∧ test z ∧ ∀ i, i ≤ t → test i → i ≤ z := by
  induction t with
  | zero => exact ⟨0, Nat.le_refl _, start, fun _ le _ => le⟩
  | succ t ih =>
    by_cases yes : test (t+1)
    · exact ⟨_, Nat.le_refl _, yes, fun _ le _ => le⟩
    · obtain ⟨z, bound, hit, cover⟩ := ih
      refine ⟨z, by omega, hit, ?_⟩
      intro i le ok
      by_cases eq : i = t+1
      · subst i
        exact (yes ok).elim
      · exact cover i (by omega) ok

theorem scoreCriterion (f : X → Nat) (weak : X → X → Prop) (K : Nat)
    (bit : ∀ x, f x ≤ 1) (pos : 0 < K) :
    (∀ x, ¬path f weak (2*K) x) ↔
    ∃ z : X → Nat, (∀ x, z x < 2*K ∧ z x % 2 = f x) ∧
      (∀ x y, f x ≠ f y → weak x y → z x < z y) := by
  constructor
  · intro none
    have ex := fun x : X => lastTrue (fun i => path f weak i x)
      (show path f weak 0 x from True.intro) (2*K)
    let z := fun x => Classical.choose (ex x)
    have info (x : X) : z x ≤ 2*K ∧ path f weak (z x) x ∧
        ∀ i, i ≤ 2*K → path f weak i x → i ≤ z x :=
      Classical.choose_spec (ex x)
    have strict (x : X) : z x < 2*K := by
      obtain ⟨le, ok, _⟩ := info x
      by_cases eq : z x = 2*K
      · rw [eq] at ok
        exact (none x ok).elim
      · omega
    have parity (x : X) : z x % 2 = f x := by
      obtain ⟨_, ok, upper⟩ := info x
      cases eq : z x with
      | zero =>
        by_cases one : f x = 1
        · have := upper 1 (by omega) (show path f weak 1 x from one)
          omega
        · have := bit x
          omega
      | succ j =>
        rw [eq] at ok
        exact pathParity bit j ok
    refine ⟨z, fun x => ⟨strict x, parity x⟩, ?_⟩
    intro x y ne link
    have step : path f weak (z x + 1) y := by
      cases eq : z x with
      | zero =>
        have := parity x
        have := bit y
        rw [path]
        omega
      | succ j =>
        have ok := (info x).2.1
        rw [eq] at ok
        exact ⟨x, ok, ne, link⟩
    exact (info y).2.2 _ (strict x) step
  · rintro ⟨z, valid, inc⟩
    have bound : ∀ j x, path f weak j x → j ≤ z x := by
      intro j
      induction j with
      | zero => intros; omega
      | succ j ih =>
        intro x p
        cases j with
        | zero =>
          have := (valid x).2
          rw [path] at p
          omega
        | succ i =>
          obtain ⟨y, old, ne, edge⟩ := p
          have := inc _ _ ne edge
          have := ih _ old
          omega
    intro x full
    exact Nat.not_lt_of_le (bound _ _ full) (valid x).1

-- The threshold tests are only constrained across opposite parities.
-- Prefix conjunctions and suffix disjunctions bound the old score.
theorem sandwich (hit : Nat → Prop) (z t : Nat) (bound : z ≤ t)
    (start : hit 0) (stop : ¬hit (t+1))
    (yes : ∀ j, j ≤ z → j%2 = z%2 → hit j)
    (no : ∀ j, z < j → j ≤ t+1 → j%2 ≠ z%2 → ¬hit j) :
    ∃ l u, l ≤ z ∧ z ≤ u ∧ u ≤ t ∧ l%2 = z%2 ∧ u%2 = z%2 ∧
      (∀ i, i ≤ t → ((∀ j, j ≤ i → hit j) ↔ i ≤ l)) ∧
      (∀ i, i ≤ t → ((∃ j, i ≤ j ∧ j ≤ t ∧ hit j) ↔ i ≤ u)) := by
  let good := fun i => ∀ j, j ≤ i → hit j
  have base : good 0 := fun j le => (show 0 = j by omega) ▸ start
  obtain ⟨l, cap, hl, low⟩ := lastTrue good base (t+1)
  obtain ⟨u, top, hu, high⟩ := lastTrue hit start t
  have lt : l ≤ t := by
    by_cases br : t+1 ≤ l
    · exact (stop (hl _ br)).elim
    · omega
  have fail : ¬hit (l+1) := by
    intro pass
    have allOk : good (l+1) := by
      intro j le
      by_cases eq : j = l+1
      · rw [eq]
        exact pass
      · exact hl j (by omega)
    have := low _ (by omega) allOk
    omega
  have lz : l ≤ z := by
    by_cases small : z+1 ≤ l
    · exact (no (z+1) (by omega) (by omega) (by omega) (hl _ small)).elim
    · omega
  have zu := high z bound (yes z (by omega) rfl)
  have lp : l%2 = z%2 := by
    by_cases eq : l%2 = z%2
    · exact eq
    · exact (fail (yes _ (by omega) (by omega))).elim
  have up : u%2 = z%2 := by
    by_cases eq : u%2 = z%2
    · exact eq
    · exact (no u (by omega) (by omega) eq hu).elim
  refine ⟨l, u, lz, zu, top, lp, up, ?_, ?_⟩
  · intro i le
    exact ⟨low _ (by omega), fun small j ji => hl _ (by omega)⟩
  · intro i _
    constructor
    · rintro ⟨j, ij, jt, hitJ⟩
      exact Nat.le_trans ij (high _ jt hitJ)
    · exact fun small => ⟨u, small, top, hu⟩

#print axioms pathParity
#print axioms lastTrue
#print axioms scoreCriterion
#print axioms sandwich
end OrbitLevels
