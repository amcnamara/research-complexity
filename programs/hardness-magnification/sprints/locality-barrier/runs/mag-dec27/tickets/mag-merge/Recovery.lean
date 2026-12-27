import Std

/- A residual class compares rows by all possible outside completions.
   A private column for each small row suffices even if other columns
   can complete several small patterns at once. -/
namespace MergeRecovery
variable {A B C : Type}

def Recovers (Y : A → B → Prop) : Prop :=
  ∀ x x', (∃ y, Y x y) → (∀ y, Y x y ↔ Y x' y) → x = x'

def UniqueColumn (Y : A → B → Prop) (x : A) : Prop :=
  ∃ y, Y x y ∧ ∀ x', Y x' y → x = x'

theorem privateOrUnique (Y : A → B → Prop) (small : A → Prop)
    (marked : ∀ x, small x → UniqueColumn Y x)
    (other : ∀ x x' y, ¬ small x → ¬ small x' → Y x y → Y x' y → x = x') :
    Recovers Y := by
  rintro x x' ⟨y,hy⟩ h
  by_cases hx : small x
  · obtain ⟨z,hz,hu⟩ := marked _ hx
    exact hu x' ((h z).mp hz)
  by_cases hx' : small x'
  · obtain ⟨z,hz,hu⟩ := marked _ hx'
    exact (hu x ((h z).mpr hz)).symm
  exact other _ _ _ hx hx' hy ((h y).mp hy)

def unionOfThree (D S T : A → B → Prop) (x : A) (y : B) : Prop :=
  D x y ∨ S x y ∨ T x y

theorem threeKinds (D S T : A → B → Prop) (small : A → Prop)
    (middle : ∀ x x' y, D x y → D x' y → x = x')
    (complementary : ∀ x x' y, T x y → T x' y → x = x')
    (separate : ∀ x x' y, D x y → T x' y → False)
    (sparse : ∀ x y, S x y → small x)
    (marker : ∀ x, small x → ∃ y, T x y ∧ ∀ x', ¬ S x' y) :
    Recovers (unionOfThree D S T) := by
  apply privateOrUnique _ small
  · intro x hx
    obtain ⟨y,hy,excl⟩ := marker _ hx
    refine ⟨y, Or.inr (Or.inr hy), ?_⟩
    rintro x' (h | h | h)
    · exact (separate _ _ _ h hy).elim
    · exact (excl _ h).elim
    · exact complementary _ _ _ hy h
  · intro x x' y hn hn' h h'
    have live : D x y ∨ T x y := by
      rcases h with h | h | h
      · exact Or.inl h
      · exact (hn (sparse _ _ h)).elim
      · exact Or.inr h
    have live' : D x' y ∨ T x' y := by
      rcases h' with h | h | h
      · exact Or.inl h
      · exact (hn' (sparse _ _ h)).elim
      · exact Or.inr h
    rcases live with hd | ht <;> rcases live' with hd' | ht'
    · exact middle _ _ _ hd hd'
    · exact (separate _ _ _ hd ht').elim
    · exact (separate _ _ _ hd' ht).elim
    · exact complementary _ _ _ ht ht'

theorem subblock (Y : A × C → B → Prop) (h : Recovers Y) :
    Recovers (fun a (cb : C × B) => Y (a, cb.1) cb.2) := by
  rintro a a' ⟨⟨c,b⟩,hlive⟩ heq
  have e : (a,c) = (a',c) :=
    h _ _ ⟨b, hlive⟩ (fun b' => heq (c,b'))
  exact congrArg Prod.fst e

#print axioms privateOrUnique
#print axioms threeKinds
#print axioms subblock
end MergeRecovery
