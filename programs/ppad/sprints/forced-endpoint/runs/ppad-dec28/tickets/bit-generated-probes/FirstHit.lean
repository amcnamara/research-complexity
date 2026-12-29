import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Finset.Card

/- One query returns both parent bits at an address. A tree may depend
   on the requested print, the operation and both local operand bits.
   The proof only replays actual histories, never fills a partial one. -/
namespace FirstHit
abbrev Pair := Bool × Bool
inductive Tree (D : Type)
  | leaf (v : Bool)
  | ask (address : D) (next : Pair → Tree D)

variable {D K : Type}

def run (a : D → Pair) : Tree D → Bool
  | .leaf v => v
  | .ask x next => run a (next (a x))

def reads (a : D → Pair) : Tree D → List (D × Pair)
  | .leaf _ => []
  | .ask x next => (x, a x) :: reads a (next (a x))

theorem replay (a b : D → Pair) (t : Tree D)
    (h : ∀ p ∈ reads a t, b p.1 = p.2) : run b t = run a t := by
  induction t with
  | leaf => rfl
  | ask i next ih =>
    have hi : b i = a i := h (i, a i) (by simp [reads])
    simp only [run, hi]
    exact ih _ (fun p hp => h p (by simp [reads, hp]))

theorem actual (b : D → Pair) (t : Tree D) :
    ∀ p ∈ reads b t, b p.1 = p.2 := by
  induction t with
  | leaf => simp [reads]
  | ask i next ih =>
    intro p hp
    simp only [reads, List.mem_cons] at hp
    rcases hp with rfl | tail
    · rfl
    · exact ih _ _ tail

def plain (op : Bool) (v : Pair) := if op then v.1 || v.2 else v.1 && v.2
variable (tree : D → Bool → Pair → Tree D) (op : D → Bool)
  (pair : D → D → Pair) (key : D → K)

def record (x : D) :=
  (key x, op x, pair x x, reads (pair x) (tree x (op x) (pair x x)))

/-- x supplies a representative prefix, y the output row on which we
    replay it. Local agreement follows from the partial assignment if
    there was no earlier hit. The two trees can be different. -/
theorem transfer (x y : D)
    (equal : record tree op pair key x = record tree op pair key y)
    (early : Prop)
    (ordinary : key x = key y → ¬early → pair x y = pair x x)
    (err : run (pair y) (tree y (op y) (pair y y)) ≠ plain (op y) (pair y y)) :
    early ∨ run (pair x) (tree y (op x) (pair x y)) ≠ plain (op x) (pair x y) := by
  by_cases h : early
  · exact Or.inl h
  simp only [record, Prod.mk.injEq] at equal
  obtain ⟨hk, ho, ha, hr⟩ := equal
  right
  rw [ordinary hk h, ho, ha]
  have agree : ∀ p ∈ reads (pair y) (tree y (op y) (pair y y)), pair x p.1 = p.2 := by
    rw [← hr]
    exact actual _ _
  rw [replay _ _ _ agree]
  exact err

open scoped Classical in
/-- Count records when one prefix hits all rows with the same record.
    The prefix cost already includes all its physical gates. -/
theorem count (family : Finset D)
    (hits : D → Finset D) (R : ℕ)
    (budget : ∀ x ∈ family, (hits x).card ≤ R)
    (covers : ∀ x ∈ family, ∀ y ∈ family,
      record tree op pair key x = record tree op pair key y → y ∈ hits x) :
    family.card ≤ (family.image (record tree op pair key)).card * R := by
  let sig := record tree op pair key
  have bound : ∀ c ∈ family.image sig,
      (family.filter (fun y => sig y = c)).card ≤ R := by
    intro c hc
    obtain ⟨x,hx,rfl⟩ := Finset.mem_image.mp hc
    refine (Finset.card_le_card ?_).trans (budget x hx)
    intro y hy
    obtain ⟨mem,e⟩ := Finset.mem_filter.mp hy
    exact covers x hx y mem e.symm
  have h := Finset.sum_le_sum bound
  rw [← Finset.card_eq_sum_card_fiberwise (fun x hx => Finset.mem_image_of_mem sig hx)] at h
  simpa [sig] using h

#print axioms replay
#print axioms actual
#print axioms transfer
#print axioms count
end FirstHit
