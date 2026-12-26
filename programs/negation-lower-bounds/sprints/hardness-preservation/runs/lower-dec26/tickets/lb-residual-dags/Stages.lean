import Std.Tactic

/- Deterministic parts of (10)–(23). Positions include all words.
   endMask includes the other words. mid is isolated on the active word. -/
namespace Dags

abbrev Mask (α : Type) := α → Prop

variable {α ε σ : Type}

def below (A B : Mask α) : Prop := ∀ x, A x → B x
def join (A B : Mask α) : Mask α := fun x => A x ∨ B x
def diff (A B : Mask α) : Mask α := fun x => A x ∧ ¬ B x
def insertBit (A : Mask α) (j : α) : Mask α := fun x => A x ∨ x = j

def passes (g : ε → Mask α → Prop) (clique : ε → Prop) (X : Mask α) : Prop :=
  ∀ e, clique e → g e X

/- The labels on fresh bits are represented by arbitrary collections of terms.
   The lower bound supplies a term inside Z. The upper bound is needed only
   above the fresh increment, so that adjoining the term to mid suffices. -/
theorem sameClique
    (g : ε → Mask α → Prop) (clique live : ε → Prop)
    (label : ε → Mask α → Prop) (core strong : ε → Mask α)
    (P Z M mid endMask W : Mask α)
    (mono : ∀ e A B, below A B → g e A → g e B)
    (nested : below mid endMask) (reserve : below W endMask)
    (outside : ∀ e, clique e → ¬live e → g e P → g e endMask)
    (lower : ∀ e, live e → g e P → ∃ T, label e T ∧ below T Z)
    (upper : ∀ e T, live e → label e T → g e (join mid T))
    (longTerms : ∀ e T, live e → label e T → below T Z →
      ∀ x, M x → T x → ∀ y, T y → y = x)
    (pivots : ∀ e x, live e → M x → ¬g e endMask →
      g e (insertBit mid x) → core e x)
    (weak : ∀ e x, live e → M x → ¬g e endMask →
      g e P → g e (insertBit mid x) → core e x → strong e x)
    (tested : ∀ e x, live e → M x → ¬g e endMask → strong e x →
      ∀ y, strong e y → g e (insertBit endMask y))
    (covered : ∀ e x, M x → strong e x → ∃ y, y ≠ x ∧ strong e y ∧ W y)
    (yes : passes g clique P) :
    passes g clique (join endMask (diff Z M)) := by
  intro e he
  have old := yes e he
  have extend : g e endMask → g e (join endMask (diff Z M)) :=
    mono e _ _ (fun _ h => Or.inl h)
  by_cases already : g e endMask
  · exact extend already
  by_cases used : live e
  · obtain ⟨T, labelled, inside⟩ := lower e used old
    have lift := upper e T used labelled
    by_cases hit : ∃ x, M x ∧ T x
    · obtain ⟨x, removed, present⟩ := hit
      have one := longTerms e T used labelled inside x removed present
      have atX : g e (insertBit mid x) := by
        refine mono e _ _ ?_ lift
        intro y hy
        exact Or.imp_right (one y) hy
      have hx := weak e x used removed already old atX (pivots e x used removed already atX)
      obtain ⟨y, _, hy, inW⟩ := covered e x removed hx
      apply extend
      refine mono e _ _ ?_ (tested e x used removed already hx y hy)
      intro z hz
      rcases hz with h | rfl
      · exact h
      · exact reserve _ inW
    · refine mono e _ _ ?_ lift
      intro x h
      rcases h with h | h
      · exact Or.inl (nested x h)
      · exact Or.inr ⟨inside x h, fun hx => hit ⟨x, hx, h⟩⟩
  · exact extend (outside e he used old)

open Classical in
noncomputable def bit (X : Mask α) (x : α) : Nat := if X x then 1 else 0

noncomputable def count (X : Mask α) : List α → Nat
  | [] => 0
  | x :: xs => bit X x + count X xs

/- For a list of all positions, Z is what the old support used outside
   its mask. S would be a support surviving the deletion. -/
theorem outsideCount (xs : List α) (S Z M R : Mask α)
    (sub : below M Z) (survives : below S (join R (diff Z M))) :
    count (diff S R) xs + count M xs ≤ count Z xs := by
  classical
  induction xs with
  | nil => simp [count]
  | cons x xs ih =>
    have atX : bit (diff S R) x + bit M x ≤ bit Z x := by
      by_cases d : diff S R x
      · have h := (survives x d.1).resolve_left d.2
        simp [bit, d, h.1, h.2]
      · by_cases m : M x
        · simp [bit, d, m, sub x m]
        · simp [bit, d, m]
    simp only [count]
    omega

theorem lose (xs : List α) (family : Mask α → Prop)
    (Z M R Y : Mask α) (next : Nat)
    (sub : below M Z) (fresh : below Z Y)
    (minimum : ∀ S, family S → below S (join R Y) → next ≤ count (diff S R) xs)
    (gain : count Z xs < count M xs + next) :
    ¬ ∃ S, family S ∧ below S (join R (diff Z M)) := by
  rintro ⟨S, belongs, survives⟩
  have fits : below S (join R Y) := by
    intro x sx
    exact Or.imp_right (fun h => fresh x h.1) (survives x sx)
  have floorBound := minimum S belongs fits
  have upperBound := outsideCount xs S Z M R sub survives
  omega

/- Sum over a finite multiset of trials, with repeated entries representing
   integer weights. A trial carries the whole chain and all its stage tests. -/
def total (f : Nat → Nat) : Nat → Nat
  | 0 => 0
  | t+1 => total f t + f t

def mass (f : σ → Nat) : List σ → Nat
  | [] => 0
  | x :: xs => f x + mass f xs

theorem mass_le {f g : σ → Nat} (xs : List σ)
    (le : ∀ x ∈ xs, f x ≤ g x) : mass f xs ≤ mass g xs := by
  induction xs with
  | nil => exact Nat.le_refl 0
  | cons x xs ih =>
    exact Nat.add_le_add (le x (by simp))
      (ih (fun y hy => le y (List.mem_cons_of_mem x hy)))

theorem stageExists (samples : List σ) (T : Nat)
    (d removed error : σ → Nat → Nat) (ok : σ → Nat → Prop)
    (fall : ∀ x ∈ samples, ∀ t < T, d x (t+1) ≤ d x t)
    (charge : ∀ x ∈ samples, ∀ t < T, ¬ok x t → removed x t ≤ error x t)
    (many : mass (fun x => d x 0 + total (error x) T) samples <
      mass (fun x => total (removed x) T) samples) :
    ∃ x ∈ samples, ∃ t < T, ok x t ∧ d x t < removed x t + d x (t+1) := by
  apply Classical.byContradiction
  intro none
  apply Nat.not_le_of_gt many
  apply mass_le
  intro x hx
  have run : ∀ s ≤ T, total (removed x) s + d x s ≤ d x 0 + total (error x) s := by
    intro s
    induction s with
    | zero => simp [total]
    | succ s ih =>
      intro available
      have past := ih (by omega)
      have step := fall x hx s available
      simp only [total]
      by_cases good : ok x s
      · have bound : ¬d x s < removed x s + d x (s+1) :=
          fun h => none ⟨x, hx, s, available, good, h⟩
        omega
      · have bound := charge x hx s available good
        omega
  exact Nat.le_trans (Nat.le_add_right _ _) (run T (Nat.le_refl T))

#print axioms sameClique
#print axioms outsideCount
#print axioms lose
#print axioms stageExists
end Dags
