import Std.Tactic

/-!
Finite counting steps in (7) and (9). Use a list with each element once
for the uniform experiment. The two one-sided fiber counts in (7) and
the supply of disjoint witnesses in (9) are hypotheses.
-/
namespace Opening
open Classical

variable {I E C : Type}
abbrev Part (I : Type) := I → Prop
noncomputable def card (xs : List I) (p : Part I) : Nat :=
  (xs.filter (fun i => decide (p i))).length

theorem mono (xs : List I) (p q : Part I) (h : ∀ i, p i → q i) :
    card xs p ≤ card xs q := by
  induction xs with
  | nil => simp [card]
  | cons i xs ih =>
    have hi := h i
    unfold card at *
    by_cases a : p i <;> by_cases b : q i <;> simp [a,b] at * <;> omega

theorem union_le (xs : List I) (p q : Part I) :
    card xs (fun i => p i ∨ q i) ≤ card xs p + card xs q := by
  induction xs with
  | nil => simp [card]
  | cons i xs ih =>
    unfold card at *
    by_cases a : p i <;> by_cases b : q i <;> simp [a,b] at * <;> omega

theorem sum_disjoint (xs : List I) (p q : Part I) (h : ∀ i, p i → ¬ q i) :
    card xs (fun i => p i ∨ q i) = card xs p + card xs q := by
  induction xs with
  | nil => simp [card]
  | cons i xs ih =>
    have hi := h i
    unfold card at *
    by_cases a : p i <;> by_cases b : q i <;> simp [a,b] at * <;> omega

def fake (x y u v : Part I) : Part I := fun i => u i ∧ ¬ v i ∧ ¬ (x i ∧ ¬ y i)

-- The first virtual support on one pair crosses the second virtual
-- support on another pair on the same transcript.
theorem crossing (xs : List I) (x y u v left right : Part I) (b : Nat)
    (l : ∀ i, left i → u i ∧ ¬ v i ∧ ¬ x i)
    (r : ∀ i, right i → u i ∧ ¬ v i ∧ y i)
    (sep : ∀ i, left i → ¬ right i)
    (ml : b / 2 < card xs left) (mr : b / 2 < card xs right) :
    b < card xs (fake x y u v) := by
  have sub : ∀ i, left i ∨ right i → fake x y u v i := by
    intro i a
    rcases a with a|a
    · obtain ⟨h,g,k⟩ := l i a
      exact ⟨h,g,fun e => k e.1⟩
    · obtain ⟨h,g,k⟩ := r i a
      exact ⟨h,g,fun e => e.2 k⟩
  have hc := mono xs _ _ sub
  rw [sum_disjoint xs _ _ sep] at hc
  omega

theorem coverBound (edges : List E) (names : List C) (accept : C → E → Prop)
    (B : Nat) (one : ∀ c, card edges (accept c) ≤ B) :
    card edges (fun e => ∃ c ∈ names, accept c e) ≤ names.length * B := by
  induction names with
  | nil => simp [card]
  | cons c cs ih =>
    have perm : ∀ e, (∃ a ∈ c :: cs, accept a e) →
        accept c e ∨ (∃ a ∈ cs, accept a e) := by
      rintro e ⟨a,h,ha⟩
      rcases List.mem_cons.mp h with eq|mem
      · subst a
        exact Or.inl ha
      · exact Or.inr ⟨a,mem,ha⟩
    have h1 := mono edges _ _ perm
    have h2 := union_le edges (accept c) (fun e => ∃ a ∈ cs, accept a e)
    have h3 := one c
    rw [List.length_cons, Nat.succ_mul]
    omega

-- The local edit sets are represented by their sizes. A one-sided hit
-- means a guessed list of ceiling(j/2) positions lies in the true difference.
theorem fiber (edges : List E) (names : List C) (accept : C → E → Prop)
    (L R : C → E → Prop) (na nb : C → E → Nat) (j B : Nat)
    (all : ∀ e, ∃ c ∈ names, accept c e)
    (edited : ∀ c e, accept c e → j ≤ na c e + nb c e)
    (left : ∀ c e, accept c e → (j+1)/2 ≤ na c e → L c e)
    (right : ∀ c e, accept c e → (j+1)/2 ≤ nb c e → R c e)
    (lp : ∀ c, card edges (L c) ≤ B) (rp : ∀ c, card edges (R c) ≤ B) :
    edges.length ≤ names.length * (2*B) := by
  have one (c : C) : card edges (accept c) ≤ 2*B := by
    have sub : ∀ e, accept c e → L c e ∨ R c e := by
      intro e h
      have he := edited c e h
      by_cases a : (j+1)/2 ≤ na c e
      · exact Or.inl (left c e h a)
      · exact Or.inr (right c e h (by omega))
    have h1 := mono edges _ _ sub
    have h2 := union_le edges (L c) (R c)
    have h3 := lp c
    have h4 := rp c
    omega
  have h := coverBound edges names accept (2*B) one
  have full (ls : List E) : card ls (fun e => ∃ c ∈ names, accept c e) = ls.length := by
    induction ls with
    | nil => simp [card]
    | cons i ls ih =>
      unfold card at *
      rw [List.filter_cons]
      rw [if_pos (by simpa using all i), List.length_cons, ih, List.length_cons]
  rwa [full] at h

#print axioms crossing
#print axioms fiber
end Opening
