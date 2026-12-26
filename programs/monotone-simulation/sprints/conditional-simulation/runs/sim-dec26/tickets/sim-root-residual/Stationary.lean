import Std

namespace RepeatTerminal

/- A numerical descent along the transition (word, address). -/
variable {X : Type}
def remaining (M : Nat) (f : X → Nat → Nat) (x : X) (u : Nat) :=
  if u = f x u then 0 else if u < f x u then M-u else u

def potential (M : Nat) (wt : X → Nat) (f : X → Nat → Nat) (x : X) (u : Nat) :=
  wt x * (M+1) + remaining M f x u

theorem bound (M : Nat) (f : X → Nat → Nat) (x : X) (u : Nat)
    (hu : u ≤ M) : remaining M f x u ≤ M := by
  unfold remaining
  split <;> try split
  all_goals omega

theorem decrease (M : Nat) (wt : X → Nat) (f : X → Nat → Nat)
    (x y : X) (u v : Nat)
    (mono : ∀ a b, a ≤ b → f x a ≤ f x b)
    (hv : v ≤ M) (eq : f x u = v)
    (del : wt y < wt x ∨ y = x) (change : y ≠ x ∨ v ≠ u) :
    potential M wt f y v < potential M wt f x u := by
  unfold potential
  rcases del with h | h
  · have p := Nat.mul_le_mul_right (M+1) h
    change (wt y + 1) * (M+1) ≤ _ at p
    rw [Nat.add_mul, Nat.one_mul] at p
    have := bound M f y v hv
    omega
  · subst y
    have diff : v ≠ u := change.resolve_left (fun h => h rfl)
    by_cases up : u ≤ v
    · have h := mono u v up
      unfold remaining
      repeat' split
      all_goals omega
    · have h := mono v u (by omega)
      unfold remaining
      repeat' split
      all_goals omega

theorem found (x : Nat → X) (p : X → Nat) (n : Nat)
    (desc : ∀ i, x (i+1) ≠ x i → p (x (i+1)) < p (x i))
    (length : p (x 0) < n) : ∃ i, i < n ∧ x (i+1) = x i := by
  apply Classical.byContradiction
  intro none
  have aux : ∀ i, i ≤ n → p (x i) + i ≤ p (x 0) := by
    intro i
    induction i with
    | zero => simp
    | succ i ih =>
      intro h
      have step := desc i (fun e => none ⟨i,h,e⟩)
      have := ih (Nat.le_of_succ_le h)
      omega
  have := aux n (Nat.le_refl n)
  omega

theorem neededLow (m v z a : Nat) (small : z + v ≤ m)
    (p0 : Prop) (ok : p0 ∨ m ≤ z + a) : p0 ∨ v ≤ a := by
  rcases ok with h|h
  · exact Or.inl h
  · exact Or.inr (by omega)

theorem neededHigh (m s q v a : Nat) (atUpper : q + v = m+s+1)
    (p0 p1 : Prop) (live : p1)
    (ok : ¬(p0 ∨ (p1 ∧ m+s < q+a))) : ¬(p0 ∨ v ≤ a) := by
  intro h
  rcases h with h|h
  · exact ok (Or.inl h)
  · exact ok (Or.inr ⟨live,by omega⟩)

theorem twoCaps (m z a lo hi : Nat)
    (start : m ≤ z+a)
    (B C : Prop) [Decidable B] [Decidable C]
    (first : ¬B → m ≤ z+hi) (second : ¬C → m ≤ z+lo) :
    let b := if B then a else min a hi
    m ≤ z + (if C then b else min b lo) := by
  by_cases hb : B <;> by_cases hc : C
  · simpa [hb,hc] using start
  · have := second hc
    simp only [hb,hc,if_true,if_false]
    omega
  · have := first hb
    simp only [hb,hc,if_true,if_false]
    omega
  · have u := first hb
    have v := second hc
    simp only [hb,hc,if_true,if_false]
    omega

theorem highMarker (m w r bits outside : Nat)
    (low : outside + bits = m)
    (miss : outside < m - w + r + 1) (fit : w ≤ m)
    (missingBit : bits + r + 1 ≤ w) : False := by omega

theorem weights (m l q p w g r : Nat)
    (positive : l+w ≤ p) (start : p ≤ m) (span : 0 < g ∧ g < r)
    (diff : q = l + g) :
    q+(p-l-w)+(r-g)+w+(m-p) = m+r ∧
    m-l ≤ m+(r-1)-q ∧ q+(m+(r-1)-q)+1 = m+r := by omega

#print axioms bound
#print axioms decrease
#print axioms found
#print axioms neededLow
#print axioms neededHigh
#print axioms twoCaps
#print axioms highMarker
#print axioms weights
end RepeatTerminal
