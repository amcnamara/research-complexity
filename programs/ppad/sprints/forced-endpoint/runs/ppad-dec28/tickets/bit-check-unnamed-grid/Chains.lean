import Mathlib.Data.Fintype.Card
import Mathlib.Data.Finset.Max

/- The same yes answers may participate in many tests. A certificate
   asserts only positive answers. The two underlying decoders and sets
   of true answers are arbitrary, including on unreachable branches. -/

namespace Unsupplied
open Finset
variable {k : ℕ}
abbrev Answers (k : ℕ) := Finset (Fin k)
abbrev Decoder (k : ℕ) := Answers k → Bool

inductive Changes (f : Decoder k) : ℕ → Answers k → Prop
  | base : Changes f 0 ∅
  | step {i : ℕ} {U V : Answers k} :
      Changes f i U → U ⊂ V → f U ≠ f V → Changes f (i+1) V

def turn (b : Bool) : ℕ → Bool
  | 0 => b
  | i+1 => !(turn b i)

def Cert (f : Decoder k) (Y : Answers k) (i : ℕ) :=
  ∃ U, Changes f i U ∧ U ⊆ Y

variable {f : Decoder k} {Y U : Answers k} {i : ℕ}

theorem bound (h : Changes f i U) : i ≤ U.card := by
  induction h with
  | base => exact Nat.zero_le _
  | step _ sub _ ih => exact Nat.lt_of_le_of_lt ih (card_lt_card sub)

theorem parity (h : Changes f i U) : turn (f ∅) i = f U := by
  induction h with
  | base => rfl
  | @step j A B _ _ ne ih =>
    rw [turn, ih]
    cases ha : f A <;> cases hb : f B <;> first | rfl | exact (ne (ha.trans hb.symm)).elim

theorem monotone {Z : Answers k} (h : Cert f Y i) (inc : Y ⊆ Z) : Cert f Z i := by
  obtain ⟨W, path, sub⟩ := h
  exact ⟨W, path, Subset.trans sub inc⟩

theorem earlier (h : Cert f Y (i+1)) : Cert f Y i := by
  obtain ⟨_, path, sub⟩ := h
  cases path with
  | @step _ A _ prev strict _ => exact ⟨A, prev, Subset.trans strict.1 sub⟩

theorem cap (h : Cert f Y i) : i ≤ k := by
  obtain ⟨A, path, _⟩ := h
  have ha := card_le_univ A
  rw [Fintype.card_fin] at ha
  exact Nat.le_trans (bound path) ha

/-- If the current parity is wrong, the true yes set witnesses one
    further change. The circuit need never certify a no answer. -/
theorem appendTrue (h : Cert f Y i) (bad : turn (f ∅) i ≠ f Y) :
    Cert f Y (i+1) ∧ turn (f ∅) (i+1) = f Y := by
  obtain ⟨W, path, sub⟩ := h
  have diff : f W ≠ f Y := by rwa [← parity path]
  have lt : W ⊂ Y := Finset.ssubset_iff_subset_ne.mpr ⟨sub, fun eq => diff (congrArg f eq)⟩
  have next := Changes.step path lt diff
  exact ⟨⟨Y, next, Subset.rfl⟩, parity next⟩

variable (seen : Bool → Prop) (ans : Bool → Answers k) (dec : Bool → Decoder k)

def Offered (j : ℕ) (c : Bool) : Prop :=
  ∃ z, seen z ∧ Cert (dec z) (ans z) j ∧ turn (dec z ∅) j = c

theorem zero (c : Bool) :
    Offered seen ans dec 0 c ↔ ∃ z, seen z ∧ dec z ∅ = c := by
  constructor
  · rintro ⟨z, ok, _, bit⟩
    exact ⟨z, ok, bit⟩
  · rintro ⟨z, ok, bit⟩
    exact ⟨z, ok, ⟨∅, .base, empty_subset _⟩, bit⟩

/-- This is the level condition used for placing a single graph and
    the two predicates for each positive level. Only obtainable original
    bits have to decode correctly. -/
theorem joint (nonempty : ∃ z, seen z) (v : Bool)
    (correct : ∀ z, seen z → dec z (ans z) = v) :
    ∃ r ≤ k, Offered seen ans dec r v ∧
      ∀ j c, Offered seen ans dec j c → j ≤ r ∧ (j = r → c = v) := by
  classical
  let A := (range (k+1)).filter (fun j => ∃ c, Offered seen ans dec j c)
  have mem (j : ℕ) (c : Bool) (h : Offered seen ans dec j c) : j ∈ A := by
    refine mem_filter.mpr ⟨mem_range.mpr ?_, c, h⟩
    obtain ⟨z, _, cert, _⟩ := h
    exact Nat.lt_succ_of_le (cap cert)
  obtain ⟨z, valid⟩ := nonempty
  have start := (zero seen ans dec (dec z ∅)).mpr ⟨z, valid, rfl⟩
  have nz : A.Nonempty := ⟨0, mem 0 _ start⟩
  let r := A.max' nz
  have atMost (j c) (h : Offered seen ans dec j c) : j ≤ r :=
    le_max' A j (mem j c h)
  have unique (c) (h : Offered seen ans dec r c) : c = v := by
    obtain ⟨b, feasible, cert, eq⟩ := h
    by_contra wrong
    have ne : turn (dec b ∅) r ≠ dec b (ans b) := by rwa [eq, correct b feasible]
    obtain ⟨more, bit⟩ := appendTrue cert ne
    have grow : Offered seen ans dec (r+1) v :=
      ⟨b, feasible, more, bit.trans (correct b feasible)⟩
    exact Nat.not_succ_le_self r (atMost _ _ grow)
  obtain ⟨le, c, h⟩ := mem_filter.mp (max'_mem A nz)
  have ok : Offered seen ans dec r v := unique c h ▸ h
  refine ⟨r, Nat.le_of_lt_succ (mem_range.mp le), ok, ?_⟩
  intro j d vote
  exact ⟨atMost _ _ vote, fun eq => unique d (eq ▸ vote)⟩

#print axioms bound
#print axioms parity
#print axioms monotone
#print axioms earlier
#print axioms cap
#print axioms appendTrue
#print axioms zero
#print axioms joint
end Unsupplied
