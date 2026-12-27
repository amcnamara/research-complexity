import Mathlib.Data.Finset.Card

/-!
An abstract version of following a path after fixing the address row.
A state has two possible next darts. Padding by a disabled dart is allowed.
The hidden input is the source walk's vector of traversal parities.
-/
namespace SparseLift

open Finset

structure Machine (State E : Type*) where
  next : State → Bool → State
  labels : State → Finset E
  enabled : State → (E → Bool) → Prop
  local_test : ∀ q f g, (∀ e ∈ labels q, f e = g e) →
    (enabled q f ↔ enabled q g)

namespace Machine
variable {State E : Type*} [DecidableEq E] (A : Machine State E)

def Valid (f : E → Bool) (q : State) : List Bool → Prop
  | [] => True
  | b :: bs => (∀ c, A.enabled (A.next q c) f ↔ b = c) ∧
      Valid f (A.next q b) bs

abbrev Tape := List (Bool × Bool)

/-- Send one pair per previously unseen label. Its first bit repeats
the chosen direction and its second gives the hidden parity. -/
noncomputable def code (f : E → Bool) (q : State) (seen : Finset E) :
    List Bool → Tape
  | [] => []
  | b :: bs =>
      ((A.labels (A.next q b) \ seen).toList.map (fun e => (b, f e))) ++
      code f (A.next q b) (A.labels (A.next q b) ∪ seen) bs

def touched (q : State) (seen : Finset E) : List Bool → Finset E
  | [] => seen
  | b :: bs =>
      touched (A.next q b) (A.labels (A.next q b) ∪ seen) bs

theorem code_length (f : E → Bool) (q : State) (seen : Finset E) (bs : List Bool) :
    (A.code f q seen bs).length + seen.card = (A.touched q seen bs).card := by
  induction bs generalizing q seen with
  | nil => simp [code,touched]
  | cons b bs ih =>
    simp only [code,touched,List.length_append,List.length_map,length_toList]
    rw [← ih, ← card_sdiff_add_card]
    omega

omit [DecidableEq E] in
private theorem unpack (b : Bool) (f g : E → Bool) (l : List E) (t u : Tape)
    (h : l.map (fun e => (b, f e)) ++ t = l.map (fun e => (b, g e)) ++ u) :
    (∀ e ∈ l, f e = g e) ∧ t = u := by
  induction l with
  | nil => simpa using h
  | cons a l ih =>
    simp only [List.map_cons, List.cons_append, List.cons.injEq, Prod.mk.injEq,
      true_and] at h
    obtain ⟨rest, same⟩ := ih h.2
    refine ⟨?_, same⟩
    intro e he
    rcases List.mem_cons.mp he with rfl | he
    · exact h.1
    · exact rest e he

private theorem same_dir (q : State) (s : Finset E) (f g : E → Bool)
    (agree : ∀ e ∈ s, f e = g e) (b c : Bool)
    (fb : ∀ d, A.enabled (A.next q d) f ↔ b = d)
    (gc : ∀ d, A.enabled (A.next q d) g ↔ c = d)
    (t u : Tape)
    (h : (A.labels (A.next q b) \ s).toList.map (fun e => (b,f e)) ++ t =
         (A.labels (A.next q c) \ s).toList.map (fun e => (c,g e)) ++ u) :
    b = c := by
  cases hb : (A.labels (A.next q b) \ s).toList with
  | nil =>
    have sub : A.labels (A.next q b) ⊆ s := by simpa using hb
    have same := A.local_test (A.next q b) f g (fun e he => agree e (sub he))
    exact ((gc b).mp (same.mp ((fb b).mpr rfl))).symm
  | cons a as =>
    cases hc : (A.labels (A.next q c) \ s).toList with
    | nil =>
      have sub : A.labels (A.next q c) ⊆ s := by simpa using hc
      have same := A.local_test (A.next q c) f g (fun e he => agree e (sub he))
      exact (fb c).mp (same.mpr ((gc c).mpr rfl))
    | cons z zs =>
      rw [hb,hc] at h
      exact congrArg Prod.fst (List.cons.inj h).1

theorem initial (q : State) (s : Finset E) (p : List Bool) : s ⊆ A.touched q s p := by
  induction p generalizing q s with
  | nil => simp [touched]
  | cons b bs ih =>
    rw [touched]
    exact Subset.trans subset_union_right (ih _ _)

/-- After padding the tapes equally, a shorter valid trace uses only labels
of the longer one, even when their inputs differ. No stop bit is needed. -/
theorem decode (q : State) (s : Finset E) (f g : E → Bool)
    (agree : ∀ e ∈ s, f e = g e) (p r : List Bool)
    (fp : A.Valid f q p) (gr : A.Valid g q r) (len : p.length ≤ r.length)
    (a z : Tape) (same : A.code f q s p ++ a = A.code g q s r ++ z) :
    A.touched q s p ⊆ A.touched q s r := by
  induction p generalizing q s r with
  | nil => exact A.initial q s r
  | cons b bs ih =>
    cases r with
    | nil => simp at len
    | cons c cs =>
      rw [Valid] at fp gr
      rw [code, code, List.append_assoc, List.append_assoc] at same
      have bc := A.same_dir q s f g agree b c fp.1 gr.1 _ _ same
      subst c
      obtain ⟨read, tail⟩ := unpack b f g _ _ _ same
      rw [touched, touched]
      apply ih _ _ _ _ fp.2 gr.2 (by simpa using len) tail
      intro e he
      by_cases hs : e ∈ s
      · exact agree e hs
      · exact read e (mem_toList.mpr (mem_sdiff.mpr ⟨(mem_union.mp he).resolve_right hs, hs⟩))

#print axioms code_length
#print axioms decode

end Machine
end SparseLift
