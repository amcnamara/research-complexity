import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Group.List.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Extract a complete intersection table from a rectangle with many disjoint pairs.
    'pairs' lists the three possibilities 00, 10, 01 independently at each bit. -/
namespace Intersection
open Classical

def Word : ℕ → Type
  | 0 => Unit
  | n+1 => Bool × Word n

abbrev Fam (n : ℕ) := Word n → Prop

def hit : (n : ℕ) → Word n → Word n → ℕ
  | 0, _, _ => 0
  | n+1, (a,x), (b,y) => (if a && b then 1 else 0) + hit n x y

def extend {n : ℕ} (a b : Bool) (xy : Word n × Word n) : Word (n+1) × Word (n+1) :=
  ((a,xy.1), (b,xy.2))

def pairs : (n : ℕ) → List (Word n × Word n)
  | 0 => [((), ())]
  | n+1 => (pairs n).map (extend false false) ++
           (pairs n).map (extend true false) ++ (pairs n).map (extend false true)

noncomputable def onPair {n : ℕ} (A B : Fam n) (xy : Word n × Word n) : ℝ :=
  if A xy.1 ∧ B xy.2 then 1 else 0

noncomputable def mass (n : ℕ) (A B : Fam n) : ℝ :=
  ((pairs n).map (onPair A B)).sum

def side {n : ℕ} (A : Fam (n+1)) (b : Bool) : Fam n := fun x => A (b,x)
def either {n : ℕ} (A : Fam (n+1)) : Fam n :=
  fun x => A (false,x) ∨ A (true,x)
def both {n : ℕ} (A : Fam (n+1)) : Fam n :=
  fun x => A (false,x) ∧ A (true,x)

theorem splitMass {n : ℕ} (A B : Fam (n+1)) :
    mass (n+1) A B ≤ mass n (either A) (side B false)
      + mass n (side A false) (either B) + mass n (both A) (both B) := by
  simp only [mass, pairs, List.map_append, List.sum_append, List.map_map]
  generalize pairs n = l
  induction l with
  | nil => simp
  | cons p l ih =>
    have h : onPair A B (extend false false p) + onPair A B (extend true false p)
               + onPair A B (extend false true p) ≤
             onPair (either A) (side B false) p + onPair (side A false) (either B) p
               + onPair (both A) (both B) p := by
      simp only [onPair, either, both, side, extend]
      by_cases a : A (false,p.1) <;> by_cases b : A (true,p.1) <;>
        by_cases c : B (false,p.2) <;> by_cases d : B (true,p.2) <;>
        simp [a,b,c,d]
    simp only [List.map_cons, List.sum_cons, Function.comp_apply]
    linarith only [ih,h]

def Fits (n m : ℕ) (A B : Fam n) : Prop :=
  ∃ f g : Word m → Word n, (∀ x, A (f x)) ∧ (∀ y, B (g y)) ∧
    ∀ x y, hit n (f x) (g y) = hit m x y

theorem leftChild {n m : ℕ} {A B : Fam (n+1)}
    (h : Fits n m (either A) (side B false)) : Fits (n+1) m A B := by
  obtain ⟨f,g,hf,hg,hx⟩ := h
  have hx' : ∀ x, ∃ b : Bool, A (b, f x) := by
    intro x
    exact (hf x).elim (fun h => ⟨false,h⟩) (fun h => ⟨true,h⟩)
  refine ⟨fun x => (choose (hx' x),f x), fun y => (false,g y),
    fun x => choose_spec (hx' x), hg, ?_⟩
  intro x y
  simp [hit, hx]

theorem rightChild {n m : ℕ} {A B : Fam (n+1)}
    (h : Fits n m (side A false) (either B)) : Fits (n+1) m A B := by
  obtain ⟨f,g,hf,hg,hx⟩ := h
  have hy : ∀ y, ∃ b : Bool, B (b, g y) := by
    intro y
    exact (hg y).elim (fun h => ⟨false,h⟩) (fun h => ⟨true,h⟩)
  refine ⟨fun x => (false,f x), fun y => (choose (hy y),g y),
    hf, fun y => choose_spec (hy y), ?_⟩
  intro x y
  simp [hit, hx]

theorem jointChild {n m : ℕ} {A B : Fam (n+1)}
    (h : Fits n m (both A) (both B)) : Fits (n+1) (m+1) A B := by
  obtain ⟨f,g,hf,hg,hx⟩ := h
  refine ⟨fun x => (x.1,f x.2), fun y => (y.1,g y.2), ?_, ?_, ?_⟩
  · rintro ⟨b,x⟩
    cases b
    · exact (hf x).1
    · exact (hf x).2
  · rintro ⟨b,y⟩
    cases b
    · exact (hg y).1
    · exact (hg y).2
  · rintro ⟨a,x⟩ ⟨b,y⟩
    simp only [hit, hx]

/-- The hypothesis prices each full subtable. The conclusion charges the
    containing rectangle for all its disjoint pairs, counting it once. -/
theorem bound (q M : ℝ) (hq : 0 < q) (hm : 0 ≤ M) (n : ℕ) (A B : Fam n)
    (cost : ∀ m, Fits n m A B → 1 ≤ M*q^m) :
    mass n A B ≤ M*(2+q)^n := by
  induction n generalizing M with
  | zero =>
    by_cases h : A () ∧ B ()
    · have hx : Fits 0 0 A B :=
        ⟨fun _ => (), fun _ => (), fun _ => h.1, fun _ => h.2, fun _ _ => rfl⟩
      simpa [mass, pairs, onPair, h] using cost 0 hx
    · simpa [mass, pairs, onPair, h] using hm
  | succ n ih =>
    have hl := ih M hm (either A) (side B false) (fun m h => cost m (leftChild h))
    have hr := ih M hm (side A false) (either B) (fun m h => cost m (rightChild h))
    have hb := ih (M*q) (mul_nonneg hm hq.le) (both A) (both B) (by
      intro m h
      have hc := cost (m+1) (jointChild h)
      rwa [pow_succ', ← mul_assoc] at hc)
    refine (splitMass A B).trans ((add_le_add (add_le_add hl hr) hb).trans ?_)
    rw [pow_succ]
    exact le_of_eq (by ring)

#print axioms splitMass
#print axioms bound
end Intersection
