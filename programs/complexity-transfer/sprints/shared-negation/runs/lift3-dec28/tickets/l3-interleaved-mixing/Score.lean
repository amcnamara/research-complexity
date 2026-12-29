import Mathlib.Data.Set.Insert
import Mathlib.Data.Nat.Basic
import Mathlib.Order.Monotone.Basic

namespace Interleaved

/-- Unroll the positive simulation with repeated cleared masks.
The second argument of C receives the simulated negative literals. -/
def band {I : Type} (wt : Set I → ℕ) (C : Set I → Set I → Prop) (k : ℕ) :
    ℕ → Set I → Prop
  | 0, s => k ≤ wt s
  | d + 1, s => k + (d + 1) ≤ wt s ∨
      (k ≤ wt s ∧ C s {i | band wt C k d (s \ {i})})

variable {I : Type} (wt : Set I → ℕ) (C : Set I → Set I → Prop) (k : ℕ)

theorem band_mono (wm : Monotone wt)
    (cm : ∀ a b c d, a ⊆ b → c ⊆ d → C a c → C b d) (d : ℕ) :
    Monotone (band wt C k d) := by
  induction d with
  | zero =>
    intro s t st hs
    exact le_trans hs (wm st)
  | succ d ih =>
    intro s t st hs
    rw [band] at hs ⊢
    rcases hs with h | ⟨h, ok⟩
    · exact Or.inl (le_trans h (wm st))
    refine Or.inr ⟨le_trans h (wm st), cm _ _ _ _ st ?_ ok⟩
    intro i hi
    exact ih (fun _ hx => ⟨st hx.1, hx.2⟩ : s \ {i} ⊆ t \ {i}) hi

theorem band_spec (f : Set I → Prop) (fm : Monotone f)
    (neg : ∀ s u v, u ⊆ v → C s u → C s v) (signed : ∀ s, C s sᶜ ↔ f s)
    (clear : ∀ s i, i ∈ s → wt s = wt (s \ {i}) + 1)
    (d : ℕ) (s : Set I) :
    band wt C k d s ↔ k + d ≤ wt s ∨ (k ≤ wt s ∧ f s) := by
  induction d generalizing s with
  | zero =>
    simp only [band, Nat.add_zero]
    exact ⟨Or.inl, fun h => h.elim id And.left⟩
  | succ d ih =>
    rw [band]
    by_cases hh : k + (d + 1) ≤ wt s
    · exact ⟨fun _ => Or.inl hh, fun _ => Or.inl hh⟩
    simp only [hh, false_or]
    constructor
    · rintro ⟨low, ok⟩
      refine ⟨low, ?_⟩
      by_contra bad
      have hs : {i | band wt C k d (s \ {i})} ⊆ sᶜ := by
        intro i hi hmem
        rcases (ih _).mp hi with h | ⟨_, hf⟩
        · have hwt := clear s i hmem
          omega
        exact bad (fm Set.diff_subset hf)
      exact bad ((signed s).mp (neg _ _ _ hs ok))
    · rintro ⟨low, yes⟩
      refine ⟨low, neg _ _ _ ?_ ((signed s).mpr yes)⟩
      intro i hi
      change band wt C k d (s \ {i})
      rw [Set.diff_singleton_eq_self hi]
      exact (ih s).mpr (Or.inr ⟨low, yes⟩)

/-- r is a clipped rank. e packages either rail and is fixed at tied ranks. -/
theorem shifted_cut {X : Type} [Preorder X] (r e : X → ℕ)
    (mono : Monotone r) (bit : ∀ x, e x ≤ 1)
    (tie : ∀ x y, x ≤ y → r x = r y → e x = e y) :
    Monotone (fun x => r x + e x) := by
  intro x y xy
  have h := mono xy
  have hx := bit x
  dsimp
  by_cases h' : r x = r y
  · rw [tie x y xy h', h']
  · omega

theorem shifted_score (w W R e : ℕ) (hw : 0 < w) :
    (W + w * (R + e)) / w = W / w + R + e := by
  rw [Nat.add_mul_div_left _ _ hw, Nat.add_assoc]

theorem reverse_comparator (x y : Bool) :
    (!(x || y) || (y && !(x && y))) = !x ∧
    (!(x || y) || (x && !(x && y))) = !y := by
  cases x <;> cases y <;> decide

/-- Given the root flags in both signs, only positive disconnection
queries are used in the connection test (15). -/
theorem recover {V : Type} (rep : V → V) (root : V → Prop) (D : V → V → Prop)
    (flag : ∀ i, root (rep i))
    (disc : ∀ i s, root s → (D i s ↔ rep i ≠ s)) (i j : V) :
    (∃ q, ∀ s, s ≠ q → ¬ root s ∨ (D i s ∧ D j s)) ↔ rep i = rep j := by
  constructor
  · rintro ⟨q, h⟩
    have a : rep i = q := by
      by_contra bad
      have t := (h _ bad).resolve_left (not_not.mpr (flag i))
      exact ((disc _ _ (flag i)).mp t.1) rfl
    have b : rep j = q := by
      by_contra bad
      have t := (h _ bad).resolve_left (not_not.mpr (flag j))
      exact ((disc _ _ (flag j)).mp t.2) rfl
    exact a.trans b.symm
  · intro equal
    refine ⟨rep i, ?_⟩
    intro s neq
    by_cases r : root s
    · have n : rep i ≠ s := Ne.symm neq
      exact Or.inr ⟨(disc _ _ r).mpr n, (disc _ _ r).mpr (equal ▸ n)⟩
    · exact Or.inl r

/-- Combine the two score-block witnesses with a positive separator on the
remaining tails. The two tails may have different cutoffs. -/
theorem remove_active {A : Type} (pos neg active lo hi other : A → Prop)
    (lo₁ : ∀ x, pos x → active x → lo x)
    (lo₀ : ∀ x, neg x → ¬ lo x)
    (hi₁ : ∀ x, pos x → hi x)
    (hi₀ : ∀ x, neg x → active x → ¬ hi x)
    (other₁ : ∀ x, pos x → ¬ active x → other x)
    (other₀ : ∀ x, neg x → ¬ active x → ¬ other x) :
    (∀ x, pos x → lo x ∨ (hi x ∧ other x)) ∧
    (∀ x, neg x → ¬ (lo x ∨ (hi x ∧ other x))) := by
  constructor
  · intro x px
    by_cases a : active x
    · exact Or.inl (lo₁ x px a)
    · exact Or.inr ⟨hi₁ x px, other₁ x px a⟩
  · intro x nx h
    have pair := h.resolve_left (lo₀ x nx)
    exact other₀ x nx (fun a => hi₀ x nx a pair.1) pair.2

/-- A two-guard agreement region suffices for both generated closures
at a fixed early flag. No behavior of the joint answer is used outside it. -/
theorem closures {A : Type} [Preorder A] (u v lower overflow ans : A → Prop)
    (up : Monotone lower) (hi : Monotone overflow)
    (accept : ∀ x, u x → lower x → ¬ overflow x → ans x)
    (reject : ∀ x, v x → lower x → ¬ overflow x → ¬ ans x) :
    (∀ x, u x → (∃ y, y ≤ x ∧ lower y ∧ ¬ overflow y) →
          overflow x ∨ (lower x ∧ ans x)) ∧
    (∀ x, v x → (∃ y, x ≤ y ∧ lower y ∧ ¬ overflow y) →
          ¬ (overflow x ∨ (lower x ∧ ans x))) := by
  constructor
  · rintro x hx ⟨y, yx, l, _⟩
    by_cases ho : overflow x
    · exact Or.inl ho
    · exact Or.inr ⟨up yx l, accept x hx (up yx l) ho⟩
  · rintro x hx ⟨y, xy, _, no⟩ h
    have zero : ¬ overflow x := fun o => no (hi xy o)
    have lx := h.resolve_left zero
    exact reject x hx lx.1 zero lx.2

#print axioms closures
#print axioms recover
#print axioms remove_active
#print axioms band_mono
#print axioms band_spec
#print axioms shifted_cut
#print axioms shifted_score
#print axioms reverse_comparator

end Interleaved
