import Mathlib.Data.Fintype.Card
import Mathlib.Data.Fintype.Prod

/-! Disjoint charges for an ordered family of Boolean intervals.
A slot is a positive wire, including a raw wire if it is a NOT input.
In `separate`, slots stand for binary physical gates alone.
-/
namespace Ordered

variable {X : Type} [Preorder X] {m q : ℕ}

/-- A nonconstant wire on two ordered intervals would have to fall. -/
theorem one {f : X → Bool} (hf : Monotone f) {a b : Fin m → X}
    (ord : ∀ i j, i < j → b i ≤ a j) {i j : Fin m}
    (ai : f (a i) = false) (bi : f (b i) = true)
    (aj : f (a j) = false) (bj : f (b j) = true) :
    i = j := by
  rcases lt_trichotomy i j with h|h|h
  · have e := hf (ord i j h)
    rw [bi, aj] at e
    exact absurd e (by decide)
  · exact h
  · have e := hf (ord j i h)
    rw [bj, ai] at e
    exact absurd e (by decide)

/-- At tight budget every interval has exactly one changing slot. -/
theorem unique (a b : Fin m → X) (ord : ∀ i j, i < j → b i ≤ a j)
    (f : Fin q → X → Bool) (hf : ∀ j, Monotone (f j)) (cap : q ≤ m)
    (hit : ∀ i, ∃ j, f j (a i) = false ∧ f j (b i) = true) :
    ∀ i, ∃! j, f j (a i) = false ∧ f j (b i) = true := by
  choose c h using hit
  have inj : Function.Injective c := by
    intro i j e
    have hi := h i
    rw [e] at hi
    exact one (hf _) ord hi.1 hi.2 (h j).1 (h j).2
  have card := Fintype.card_le_of_injective _ inj
  simp only [Fintype.card_fin] at card
  have onto : Function.Surjective c :=
    ((Fintype.bijective_iff_injective_and_card c).2
      ⟨inj, by simp only [Fintype.card_fin]; omega⟩).2
  intro i
  refine ⟨c i, h i, ?_⟩
  intro j hj
  obtain ⟨l, rfl⟩ := onto j
  have eq : l = i := one (hf _) ord (h l).1 (h l).2 hj.1 hj.2
  exact congrArg c eq

/-- With an interval's one changing test, even a single forced drop pins its
value at every interior word with prescribed output. -/
theorem recover (f : Fin q → X → Bool) (hf : ∀ j, Monotone (f j))
    (a b x : X) (ax : a ≤ x) (xb : x ≤ b)
    (c : Fin q) (only : ∀ j, f j a = false ∧ f j b = true → j = c)
    (h : Bool)
    (low : h = true → ∃ j, f j a = false ∧ f j x = true)
    (high : h = false → ∃ j, f j x = false ∧ f j b = true) :
    f c x = h := by
  cases h
  · obtain ⟨j, e, t⟩ := high rfl
    have bot := hf j ax
    rw [e] at bot
    have eq := only j ⟨le_antisymm bot (by simp), t⟩
    exact eq ▸ e
  · obtain ⟨j, e, t⟩ := low rfl
    have top := hf j xb
    rw [t] at top
    have eq := only j ⟨e, le_antisymm (by simp) top⟩
    exact eq ▸ t

/-- Each interval may use arbitrary indices into the same pool of gates.
Injectivity within an interval suffices for the full product lower bound. -/
theorem separate {r d B : ℕ} (a b : Fin r → X) (ord : ∀ i j, i < j → b i ≤ a j)
    (f : Fin B → X → Bool) (hf : ∀ j, Monotone (f j))
    (pick : Fin r → Fin d → Fin B) (inj : ∀ i, Function.Injective (pick i))
    (needed : ∀ i t, f (pick i t) (a i) = false ∧ f (pick i t) (b i) = true) :
    r * d ≤ B := by
  let map : Fin r × Fin d → Fin B := fun x => pick x.1 x.2
  have h : Function.Injective map := by
    rintro ⟨i, t⟩ ⟨j, u⟩ eq
    change pick i t = pick j u at eq
    have hi := needed i t
    rw [eq] at hi
    have same : i = j := one (hf _) ord hi.1 hi.2 (needed j u).1 (needed j u).2
    subst j
    rw [inj i eq]
  simpa only [Fintype.card_prod, Fintype.card_fin] using
    Fintype.card_le_of_injective _ h

/-- The forward recurrence with the input of the earlier NOT already available. -/
theorem combine (lo hi p : Bool) (antitone : hi ≤ lo) :
    (hi || (p && lo)) = (if !p then hi else lo) := by
  revert lo hi p
  decide

/-- If tests on two copies related by adding ports distinguish the inversions,
the lower copy alone determines the local monotone function. -/
theorem decode {D Y : Type} [Preorder Y]
    (t : X → Y) (ht : Monotone t) (n p : D → X) (copies : ∀ x, n x ≤ p x)
    (f : D → Bool)
    (dist : ∀ x y, f x = false → f y = true → ¬ t (n y) ≤ t (p x)) :
    ∀ x, f x = true ↔ ∃ y, f y = true ∧ t (n y) ≤ t (n x) := by
  intro x
  constructor
  · exact fun h => ⟨x, h, le_rfl⟩
  · rintro ⟨y, hy, h⟩
    cases hx : f x
    · exact absurd (le_trans h (ht (copies x))) (dist x y hx hy)
    · rfl

omit [Preorder X] in
/-- The lower envelope of negative constraints meets every positive ceiling
exactly under the cross-pair condition. A statement about ordered sets,
without a circuit price for the envelope. -/
theorem compatible {Y : Type} [Preorder Y]
    (neg pos : X → Prop) (t : X → Y) (r : X → ℕ)
    (dist : ∀ x y, pos x → neg y → r x < r y → ¬ t y ≤ t x) :
    ∃ cut : ℕ → Y → Prop, (∀ i, Monotone (cut i)) ∧
      (∀ x, neg x → cut (r x) (t x)) ∧
      (∀ x i, pos x → cut i (t x) → i ≤ r x) := by
  refine ⟨fun i a => ∃ y, neg y ∧ i ≤ r y ∧ t y ≤ a, ?_, ?_, ?_⟩
  · intro i a b hab
    change (∃ _, _) → _
    rintro ⟨y, hy, hi, h⟩
    exact ⟨y, hy, hi, le_trans h hab⟩
  · exact fun x hx => ⟨x, hx, le_rfl, le_rfl⟩
  · rintro x i hx ⟨y, hy, hi, h⟩
    exact le_trans hi (le_of_not_gt fun hlt => dist x y hx hy hlt h)

/-- Frozen gate comparison. The three inputs are the candidate producer,
complement of the proposed bit, and the value obtained for the tail. -/
theorem lexStep (actual proposal tail : Bool) :
    ((actual && !proposal) || ((actual || !proposal) && tail)) =
      (if actual = proposal then tail else actual) := by
  revert actual proposal tail
  decide

#print axioms decode
#print axioms compatible
#print axioms lexStep
#print axioms unique
#print axioms recover
#print axioms separate
#print axioms combine
end Ordered
