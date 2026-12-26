import Std

namespace ProjectionLabels

/- R comprises exactly the annotated positive rows under consideration.
   X i is the chosen set in base bag i. A predicate marks the rows giving
   each value, so overlap means an actual common row. -/
variable {I R : Type} {X : I → Type} (occ : ∀ i, X i → R → Prop)

def touches (s : R → Prop) : Prop :=
  ∀ i, ∃ x r, occ i x r ∧ s r

def good (tag : R → Bool) (b : Bool) : Prop :=
  touches occ (fun r => tag r = b)

theorem someGood (tag : R → Bool) (base : ∀ i, Nonempty (X i))
    (joint : ∀ i x, touches occ (occ i x)) : ∃ b, good occ tag b := by
  by_cases yes : good occ tag true
  · exact ⟨true,yes⟩
  refine ⟨false,?_⟩
  unfold good touches at yes
  obtain ⟨i, bad⟩ := Classical.not_forall.mp yes
  obtain ⟨x⟩ := base i
  intro j
  obtain ⟨y, r, hr, hx⟩ := joint i x j
  refine ⟨y, r, hr, ?_⟩
  cases eq : tag r
  · exact eq
  · exact (bad ⟨x, r, hx, eq⟩).elim

theorem partner (tag : R → Bool) (base : ∀ i, Nonempty (X i))
    (joint : ∀ i x, touches occ (occ i x)) (i₀ : I)
    (s : R → Prop) (hs : touches occ s) :
    ∃ b, good occ tag b ∧ ∃ r, s r ∧ tag r = b := by
  obtain ⟨b, hb⟩ := someGood occ tag base joint
  by_cases ok : ∃ r, s r ∧ tag r = b
  · exact ⟨b, hb, ok⟩
  have flip : ∀ r, s r → tag r = !b := by
    intro r hr
    have ne : tag r ≠ b := fun eq => ok ⟨r,hr,eq⟩
    cases b <;> cases h : tag r <;> simp_all
  obtain ⟨_, r, _, sr⟩ := hs i₀
  refine ⟨!b, ?_, r, sr, flip r sr⟩
  intro i
  obtain ⟨x, t, hx, ht⟩ := hs i
  exact ⟨x, t, hx, flip t ht⟩

/- All selected base values survive. Every good bit value receives a
   partner in every base bag by definition and in every bit bag below. -/
theorem liftBits {H : Type} (tag : H → R → Bool)
    (base : ∀ i, Nonempty (X i)) (joint : ∀ i x, touches occ (occ i x))
    (i₀ : I) :
    (∀ h, ∃ b, good occ (tag h) b) ∧
    (∀ i x h, ∃ b, good occ (tag h) b ∧ ∃ r, occ i x r ∧ tag h r = b) ∧
    (∀ h b, good occ (tag h) b → ∀ j,
      ∃ c, good occ (tag j) c ∧ ∃ r, tag h r = b ∧ tag j r = c) := by
  exact ⟨fun h => someGood occ (tag h) base joint,
    fun i x h => partner occ (tag h) base joint i₀ _ (joint i x),
    fun h b hb j => partner occ (tag j) base joint i₀ _ hb⟩

/- The two binary causes in the positive-cutoff proof.  The counts may
   overlap because a terminal can carry multiple annotations. -/
theorem splitBound (q a b K : Nat) (cover : q ≤ a+b)
    (ha : a ≤ K) (hb : b ≤ K) : q ≤ 2*K := by omega

theorem onePredecessor (q a b K : Nat) (cover : q ≤ a+b)
    (hb : b ≤ K) : q ≤ a+K := by omega

/- For ternary tags, true ANDs demand both inputs and positive OR tags
   designate a true child. Allowed means some nonzero tag survives. -/
inductive Gate where
  | leaf
  | meet (a b : Nat)
  | join (a b : Nat)

theorem forced (kind : Nat → Gate) (allowed value : Nat → Prop)
    (leaf : ∀ i, kind i = .leaf → allowed i → value i)
    (meet : ∀ i a b, kind i = .meet a b →
      a < i ∧ b < i ∧ (allowed i → allowed a ∧ allowed b) ∧
      (value a ∧ value b → value i))
    (join : ∀ i a b, kind i = .join a b →
      a < i ∧ b < i ∧ (allowed i → allowed a ∨ allowed b) ∧
      (value a ∨ value b → value i))
    (i : Nat) : allowed i → value i := by
  induction i using Nat.strongRecOn with
  | ind i ih =>
    intro yes
    cases e : kind i with
    | leaf => exact leaf i e yes
    | meet a b =>
      obtain ⟨ha,hb,demand,sem⟩ := meet i a b e
      exact sem ⟨ih a ha (demand yes).1, ih b hb (demand yes).2⟩
    | join a b =>
      obtain ⟨ha,hb,demand,sem⟩ := join i a b e
      exact sem ((demand yes).imp (ih a ha) (ih b hb))

#print axioms someGood
#print axioms partner
#print axioms liftBits
#print axioms splitBound
#print axioms onePredecessor
#print axioms forced
end ProjectionLabels
