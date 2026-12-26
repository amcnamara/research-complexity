import Std

namespace Forced

/-- Freeze the earlier NOT outputs to a prefix.
    Each node reads an increasing Boolean predicate.
    The left subtree is taken for guard zero. -/
inductive Tree {X : Type} (le : X → X → Prop) : Nat → Type where
  | leaf (F : X → Prop) (up : ∀ x y, le x y → F x → F y) : Tree le 0
  | fork {q : Nat} (G : X → Prop) (up : ∀ x y, le x y → G x → G y)
      (lo hi : Tree le q) : Tree le (q+1)

variable {X : Type} {le : X → X → Prop} {q : Nat}
open Classical in
noncomputable def word : {n : Nat} → Tree le n → X → Nat
  | _, .leaf _ _, _ => 0
  | _, .fork (q:=m) g _ lo hi, x =>
    if g x then 2^m + word hi x else word lo x

open Classical in
noncomputable def out : {n : Nat} → Tree le n → X → Prop
  | _, .leaf f _, x => f x
  | _, .fork g _ lo hi, x => if g x then out hi x else out lo x

/-- Only the path spelling the fixed threshold is used. -/
def path : {n : Nat} → Tree le n → Nat → X → Prop
  | _, .leaf _ _, _, _ => True
  | _, .fork (q:=m) g _ lo hi, k, x =>
    if k < 2^m then g x ∨ path lo k x else g x ∧ path hi (k-2^m) x

theorem rangeWord (t : Tree le q) (x : X) : word t x < 2^q := by
  induction t with
  | leaf => simp [word]
  | fork g _ lo hi lh hh =>
    rw [Nat.pow_succ,word]
    split <;> omega

theorem threshold (t : Tree le q) (k : Nat) (x : X) (hk : k < 2^q) :
    path t k x ↔ k ≤ word t x := by
  induction t generalizing k with
  | leaf =>
    simp [word,path]
    simp at hk
    omega
  | @fork m g _ lo hi lh hh =>
    have bd := rangeWord lo x
    rw [Nat.pow_succ] at hk
    rw [path,word]
    by_cases h : k < 2^m
    · rw [if_pos h,lh k h]
      by_cases e : g x <;> simp [e] <;> omega
    · rw [if_neg h,hh (k-2^m) (by omega)]
      by_cases e : g x <;> simp [e] <;> omega

theorem orderWord (t : Tree le q) {x y : X} (h : le x y) :
    word t x < word t y ∨ (word t x = word t y ∧ (out t x → out t y)) := by
  induction t with
  | leaf f hf => exact .inr ⟨rfl,hf x y h⟩
  | fork g up lo hi lh hh =>
    by_cases a : g x
    · have b := up _ _ h a
      simpa [word,out,a,b] using hh
    by_cases b : g y
    · have bd := rangeWord lo x
      left
      simp only [word,a,b,if_true,if_false]
      omega
    simpa [word,out,a,b] using lh

abbrev Mark (E : Type) := E → Prop
variable {E : Type} {apart : E → E → Prop} {M : Nat}

def sub (D C : Mark E) := ∀ e, D e → C e
def add (D : Mark E) (e : E) : Mark E := fun f => f = e ∨ D f
def clean (D : Mark E) (e : E) := ∀ f, D f → apart e f

structure Rank (apart : E → E → Prop) (M : Nat) where
  value : Mark E → Nat
  cap : ∀ D, value D ≤ M
  inc : ∀ D C, sub D C → value D ≤ value C
  rise : ∀ D e, clean (apart:=apart) D e → value D < value (add D e)

/-- Abstractly encode the two types of attainable input.
    Extra observations are allowed if the three comparisons hold. -/
noncomputable def induced (t : Tree le q)
    (base : Mark E → X) (mid : Mark E → E → X)
    (mono : ∀ D C, sub D C → le (base D) (base C))
    (sand : ∀ D e, clean (apart:=apart) D e →
      le (base D) (mid D e) ∧ le (mid D e) (base (add D e)))
    (reject : ∀ D, ¬out t (base D))
    (accept : ∀ D e, clean (apart:=apart) D e → out t (mid D e)) :
    Rank apart (2^q-1) where
  value D := word t (base D)
  cap D := by have := rangeWord t (base D); omega
  inc D C h := (orderWord t (mono D C h)).elim Nat.le_of_lt (fun e => Nat.le_of_eq e.1)
  rise D e h := by
    have a := orderWord t (sand D e h).1
    have b := orderWord t (sand D e h).2
    have first := a.elim Nat.le_of_lt (fun z => Nat.le_of_eq z.1)
    rcases b with strict | eq
    · exact Nat.lt_of_le_of_lt first strict
    exact False.elim (reject _ (eq.2 (accept D e h)))

def addList (D : Mark E) (xs : List E) : Mark E := fun e => e ∈ xs ∨ D e

theorem grow (R : Rank apart M) (D : Mark E) (xs : List E)
    (pw : xs.Pairwise apart) (free : ∀ e ∈ xs, clean (apart:=apart) D e) :
    R.value D + xs.length ≤ R.value (addList D xs) := by
  induction xs with
  | nil =>
    simp only [List.length_nil,Nat.add_zero]
    exact R.inc _ _ fun _ h => .inr h
  | cons e xs ih =>
    obtain ⟨h,tail⟩ := List.pairwise_cons.mp pw
    have k := ih tail (fun f hf => free f (List.mem_cons_of_mem e hf))
    have lift := R.rise (addList D xs) e (by
      intro f hf
      exact hf.elim (h f) (free e (by simp) f))
    have inc := R.inc (add (addList D xs) e) (addList D (e::xs)) (by
      intro f hf
      simpa [addList,add,or_assoc] using hf)
    rw [List.length_cons]
    omega

/-- A common threshold on the two certificates, allowing arbitrary slack. -/
theorem cut (R : Rank apart M) (D : Mark E) (k : Nat) :
    ((∃ xs : List E, xs.Pairwise apart ∧ (∀ e ∈ xs, D e) ∧ k ≤ xs.length) →
      k ≤ R.value D) ∧
    ((∃ xs : List E, xs.Pairwise apart ∧
      (∀ e ∈ xs, clean (apart:=apart) D e) ∧ M < k+xs.length) →
      R.value D < k) := by
  constructor
  · rintro ⟨xs,pw,h,len⟩
    have g := grow R (fun _ => False) xs pw (fun _ _ _ f => False.elim f)
    have u := R.inc (addList (fun _ => False) xs) D
      (fun e he => he.elim (h e) False.elim)
    omega
  · rintro ⟨xs,pw,h,len⟩
    have g := grow R D xs pw h
    have u := R.cap (addList D xs)
    omega

/-- The seed extension recovers the intended increasing function and
    its two actual cofactors. Truth-table check on six Boolean values. -/
theorem extension (a c g A₀ B₀ G₀ : Bool) (ok : A₀ = true → B₀ = true) :
    let G := G₀ || g
    let A := (a && G) || (c && (A₀ || g))
    let B := (a || G) || (c && B₀)
    let H := fun u => A || (B && u)
    let f₀ := A₀ || (B₀ && !G₀)
    H false = A ∧ H true = B ∧ H (!G) = (a || (c && (f₀ || g))) := by
  cases a <;> cases c <;> cases g <;> cases A₀ <;> cases B₀ <;> cases G₀ <;> simp_all

#print axioms extension
#print axioms threshold
#print axioms induced
#print axioms cut
end Forced
