import Std

namespace FaceWindow

-- The indices are positions in the attained list. Missing raw addresses
-- have no positions. A tail beyond the last index of interest is arbitrary.
def drops (f : Nat → Bool) : Nat → Nat
  | 0 => 0
  | k+1 => drops f k + (f k && !f (k+1)).toNat

theorem advance (f : Nat → Bool) {i j : Nat} (h : i ≤ j) :
    drops f i ≤ drops f j ∧
    drops f i + (f i).toNat ≤ drops f j + (f j).toNat := by
  induction h with
  | refl => exact ⟨Nat.le_refl _, Nat.le_refl _⟩
  | @step j _ ih =>
    rw [drops]
    cases a : f j <;> cases b : f (j+1) <;> simp [a,b] at ih ⊢ <;> omega

-- In a prefix with at least one retained fall, locate two retained rows
-- of opposite signs with a full rank difference paying for all the falls.
theorem ends (f : Nat → Bool) (sel : Nat → Nat) (k : Nat)
    (inc : ∀ i, i < k → sel i ≤ sel (i+1)) :
    drops (f ∘ sel) k = 0 ∨
    ∃ i j, i ≤ k ∧ j ≤ k ∧ f (sel i) = true ∧ f (sel j) = false ∧
      drops f (sel i) + drops (f ∘ sel) k ≤ drops f (sel j) ∧
      drops f (sel j) ≤ drops f (sel k) := by
  induction k with
  | zero => exact Or.inl rfl
  | succ k ih =>
    specialize ih (fun i hi => inc i (by omega))
    have move := advance f (inc k (by omega))
    rw [drops]
    simp only [Function.comp_apply]
    by_cases fall : f (sel k) = true ∧ f (sel (k+1)) = false
    · simp [fall.1,fall.2] at move
      apply Or.inr
      have one : (f (sel k) && !f (sel (k+1))).toNat = 1 := by simp [fall.1,fall.2]
      rw [one]
      rcases ih with hz|⟨i,j,hi,_,first,_,paid,bound⟩
      · exact ⟨k,k+1,by omega,Nat.le_refl _,fall.1,fall.2,by omega,Nat.le_refl _⟩
      · exact ⟨i,k+1,by omega,Nat.le_refl _,first,fall.2,by omega,Nat.le_refl _⟩
    · have none : (f (sel k) && !f (sel (k+1))).toNat = 0 := by
        cases a : f (sel k) <;> cases b : f (sel (k+1)) <;> simp [a,b] at fall ⊢
      rw [none,Nat.add_zero]
      rcases ih with hz|⟨i,j,hi,hj,first,last,paid,bound⟩
      · exact Or.inl hz
      · exact Or.inr ⟨i,j,by omega,by omega,first,last,paid,by omega⟩

theorem loss (f : Nat → Bool) (sel : Nat → Nat) (k X Y M : Nat)
    (inc : ∀ i, i < k → sel i ≤ sel (i+1))
    (room : X + Y + 1 ≤ M)
    (yes : ∀ i, i ≤ k → f (sel i) = true → Y ≤ drops f (sel i))
    (no : ∀ i, i ≤ k → f (sel i) = false → drops f (sel i) + X + 1 ≤ M) :
    drops (f ∘ sel) k + 1 + (X + Y) ≤ M := by
  rcases ends f sel k inc with hz|⟨i,j,hi,hj,first,last,paid,_⟩
  · omega
  · have := yes i hi first
    have := no j hj last
    omega

-- Clipping to the overlap also covers p ≥ t. Only the cut j=1
-- is relevant when the new width is zero.
theorem shifted {p t j x : Nat} {b : Bool}
    (yes : b = true → p ≤ x) (no : b = false → x ≤ t)
    (lo : 1 ≤ j) (hi : j ≤ 2*(t-p)+1) :
    j ≤ 2*min (x-p) (t-p) + b.toNat ↔ 2*p+j ≤ 2*x + b.toNat := by
  cases b <;> simp at yes no ⊢ <;> omega

-- The predicate C encapsulates a budget for one cut on the given domain.
def within {E : Type} (C : (E → Prop) → Prop) (vote : E → Bool)
    (R : E → Nat) (width : Nat) : Prop :=
  (∀ x, R x ≤ width) ∧
    ∀ j, 1 ≤ j → j ≤ 2*width+1 → C (fun x => j ≤ 2*R x + (vote x).toNat)

theorem clip {E : Type} {C : (E → Prop) → Prop}
    {vote : E → Bool} {R : E → Nat} {p t : Nat}
    (cuts : ∀ j, C (fun x => j ≤ 2*R x + (vote x).toNat))
    (yes : ∀ x, vote x = true → p ≤ R x)
    (no : ∀ x, vote x = false → R x ≤ t) :
    within C vote (fun x => min (R x-p) (t-p)) (t-p) := by
  refine ⟨fun _ => Nat.min_le_right _ _, ?_⟩
  intro j lo hi
  have eq : (fun x => j ≤ 2*min (R x-p) (t-p) + (vote x).toNat) =
      (fun x => 2*p+j ≤ 2*R x + (vote x).toNat) :=
    funext fun x => propext (shifted (yes x) (no x) lo hi)
  rw [eq]
  exact cuts _

-- P..P+d-1 is the weight promise. A positions are active and F is the
-- number of active ones outside the graph at X low, Y high.
theorem fill {n A F Q P d a b c e U V : Nat}
    (active : F+Q ≤ A) (small : A ≤ P) (capacity : P+d ≤ n-A+1)
    (ac : a ≤ c) (ce : c ≤ e) (eb : e ≤ b) (bq : b ≤ Q)
    (fit : (b-a+1) + (V-(c-a)) + (U-(b-e)) ≤ d) :
    ∃ r ≤ n-A, ∀ g i j : Nat, a ≤ g → g ≤ b → i ≤ U → j ≤ V →
      (e < g → i = 0) → (g < c → j = 0) →
      P+j ≤ F+r+g+i ∧ F+r+g+i < P+d+j := by
  let z := P-a+(V-(c-a))
  have base : F ≤ z ∧ P ≤ z+a ∧ P+V ≤ z+c := by unfold z; omega
  have ends : z+b < P+d ∧ z+e+U < P+d := by unfold z; omega
  refine ⟨z-F,by omega,?_⟩
  intro g i j ag gb iu jv up down
  constructor
  · by_cases h : g < c
    · have := down h
      omega
    · omega
  · by_cases h : e < g
    · have := up h
      omega
    · omega

-- Each of these four corners must fit if the face and the one-sided
-- variations at c and e fit for the same ignored filling.
theorem necessary {P d a b c e U V z : Nat}
    (ac : a ≤ c) (ce : c ≤ e) (eb : e ≤ b)
    (base : P ≤ z+a) (endpt : z+b < P+d)
    (down : P+V ≤ z+c) (up : z+e+U < P+d) :
    (b-a+1) + (V-(c-a)) + (U-(b-e)) ≤ d := by omega

#print axioms advance
#print axioms ends
#print axioms loss
#print axioms shifted
#print axioms clip
#print axioms fill
#print axioms necessary
end FaceWindow
