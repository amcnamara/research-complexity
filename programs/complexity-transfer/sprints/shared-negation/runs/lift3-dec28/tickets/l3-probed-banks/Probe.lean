import Mathlib.Tactic

namespace LiftThree.Guard.Probe

inductive Tree (B : Type) where
  | leaf (bank : B)
  | read (i : ℕ) (child : Bool → Tree B)

variable {B : Type}

def run (x : ℕ → Bool) : Tree B → B
  | .leaf b => b
  | .read i child => run x (child (x i))

def probes (x : ℕ → Bool) : Tree B → Finset ℕ
  | .leaf _ => ∅
  | .read i child => insert i (probes x (child (x i)))

/-- A completion agrees with the artificial replies at every visited node. -/
theorem stable (T : Tree B) (x y : ℕ → Bool)
    (agree : ∀ i ∈ probes x T, y i = x i) :
    run y T = run x T ∧ probes y T = probes x T := by
  induction T with
  | leaf b => exact ⟨rfl, rfl⟩
  | read i child ih =>
    have hi : y i = x i := agree i (by simp [probes])
    obtain ⟨h, k⟩ := ih (x i) (fun j hj => agree j (by simp [probes, hj]))
    simp only [run, probes, hi, h, k, and_self]

theorem survives (D W : Finset ℕ) (small : D.card < W.card) :
    ∃ i ∈ W, i ∉ D := by
  by_contra! h
  have ho : W ⊆ D := fun i hi => h i hi
  exact (Nat.not_le_of_lt small) (Finset.card_le_card ho)

/-- The completion may depend on the bank and the set of probes.
    In particular, no union over the leaves is necessary. -/
theorem afterProbes (T : Tree B) (x : ℕ → Bool) (q : ℕ)
    (fail : B → (ℕ → Bool) → Prop)
    (bound : (probes x T).card ≤ q)
    (extend : ∀ b D, (D : Finset ℕ).card ≤ q →
      ∃ y : ℕ → Bool, (∀ i ∈ D, y i = x i) ∧ fail b y) :
    ∃ y, run y T = run x T ∧ fail (run y T) y := by
  obtain ⟨y, hy, bad⟩ := extend (run x T) (probes x T) bound
  have hs := (stable T x y hy).1
  exact ⟨y, hs, hs.symm ▸ bad⟩

/-- The surviving ordered-pair tests leave no second annihilator. -/
theorem robust {A : Type} (x : A) (D : Finset ℕ)
    (nonzero : A → Prop) (kills : A → ℕ → Prop)
    (wit : A → Finset ℕ)
    (many : ∀ y, nonzero y → y ≠ x → D.card < (wit y).card)
    (sep : ∀ y i, i ∈ wit y → kills x i ∧ ¬kills y i)
    (y : A) (hy : nonzero y)
    (ann : ∀ i, i ∉ D → kills x i → kills y i) : y = x := by
  by_contra h
  obtain ⟨i, hi, hd⟩ := survives D (wit y) (many y hy h)
  exact (sep y i hi).2 (ann i hd (sep y i hi).1)

theorem budget (M d g a h y z : ℕ) (hk : 2*d ≤ M) (hd : 1 ≤ d)
    (ha : a + (g-h) ≤ d) (hg : h ≤ g) (lo : a ≤ y) (up : y < a+h)
    (low : h ≤ z) (high : z ≤ 7*h) (hz : z ≤ y) :
    let r := (M-2*d)+(d-1)+1+(d-a-(g-h))+(y-z)
    let w := (M-2*d)+(d-1)+1+(d-a-(g-h))+(g-h)+y
    M ≤ w ∧ w < M+g ∧ w-r = g-h+z ∧ g ≤ w-r ∧ w-r ≤ 7*g ∧ M ≤ r+7*g := by
  dsimp
  omega

theorem margin : (8:ℚ)*(7/8)^16 < 1 := by norm_num

#print axioms stable
#print axioms survives
#print axioms afterProbes
#print axioms robust
#print axioms budget
#print axioms margin

end LiftThree.Guard.Probe
