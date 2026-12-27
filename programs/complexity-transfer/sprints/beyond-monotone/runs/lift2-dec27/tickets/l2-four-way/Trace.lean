import Mathlib.Data.Finset.Card
import Mathlib.Data.Fintype.Card
import Mathlib.Data.Fintype.Vector
import Mathlib.Data.Finset.Max
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Fintype.BigOperators

/-! A fixed address row. Adapted from lift-affine/Decoder.lean at
170abf95fa77b2c3801b32300815177af42f5ed6. The state records the oriented
arrival. A local mate overrides the two-candidate mode. Only new labels
consume triples. We also prove the cardinal bound for the union of labels. -/
namespace FourWay

open Finset
abbrev DataBit := Bool × Bool
abbrev Letter := Bool × DataBit
abbrev Tape := List Letter

structure Machine (State E : Type*) where
  labels : State → Finset E
  mate : State → (E → DataBit) → Option State
  mateLocal : ∀ q f g, (∀ e ∈ labels q, f e = g e) → mate q f = mate q g
  next : State → Bool → State
  retained : State → (E → DataBit) → Prop
  localTest : ∀ q f g, (∀ e ∈ labels q, f e = g e) →
    (retained q f ↔ retained q g)

namespace Machine
variable {State E : Type*} [DecidableEq E] (A : Machine State E)

def dest (q : State) (f : E → DataBit) (b : Bool) : State :=
  (A.mate q f).getD (A.next q b)

def step (q : State) (f : E → DataBit) (b : Bool) : Prop :=
  match A.mate q f with
  | some _ => b = false
  | none => ∀ c, A.retained (A.next q c) f ↔ b = c

def Valid (f : E → DataBit) (q : State) : List Bool → Prop
  | [] => True
  | b :: bs => A.step q f b ∧ Valid f (A.dest q f b) bs

noncomputable def chunk (b : Bool) (f : E → DataBit) (s : Finset E) : Tape :=
  s.toList.map (fun e => (b, f e))

noncomputable def code (f : E → DataBit) (q : State) (s : Finset E) :
    List Bool → Tape
  | [] => []
  | b :: bs =>
      chunk b f (A.labels (A.dest q f b) \ s) ++
      code f (A.dest q f b) (A.labels (A.dest q f b) ∪ s) bs

def touched (f : E → DataBit) (q : State) (s : Finset E) : List Bool → Finset E
  | [] => s
  | b :: bs =>
      touched f (A.dest q f b) (A.labels (A.dest q f b) ∪ s) bs

theorem code_length (f : E → DataBit) (q : State) (s : Finset E) (bs : List Bool) :
    (A.code f q s bs).length + s.card = (A.touched f q s bs).card := by
  induction bs generalizing q s with
  | nil => simp [code,touched]
  | cons b bs ih =>
    simp only [code,touched,chunk,List.length_append,List.length_map,length_toList]
    rw [← ih, ← card_sdiff_add_card]
    omega

omit [DecidableEq E] in
private theorem unpack (b : Bool) (f g : E → DataBit) (l : List E) (t u : Tape)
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

private theorem direction (q : State) (s : Finset E) (f g : E → DataBit)
    (sub : A.labels q ⊆ s) (agree : ∀ e ∈ s, f e = g e) (b c : Bool)
    (fb : A.step q f b) (gc : A.step q g c) (t u : Tape)
    (h : chunk b f (A.labels (A.dest q f b) \ s) ++ t =
         chunk c g (A.labels (A.dest q g c) \ s) ++ u) :
    b = c ∧ A.dest q f b = A.dest q g c := by
  have same := A.mateLocal q f g fun e he => agree e (sub he)
  cases hm : A.mate q g with
  | some v =>
    simp [step,same,hm] at fb gc
    exact ⟨fb.trans gc.symm, by simp [dest,same,hm]⟩
  | none =>
    simp only [step,same,hm] at fb gc
    simp only [dest,same,hm,Option.getD,chunk] at h ⊢
    suffices bc : b = c from ⟨bc,by rw [bc]⟩
    cases hb : (A.labels (A.next q b) \ s).toList with
    | nil =>
      have incl : A.labels (A.next q b) ⊆ s := by simpa using hb
      have ht := A.localTest (A.next q b) f g (fun e he => agree e (incl he))
      exact ((gc b).mp (ht.mp ((fb b).mpr rfl))).symm
    | cons a as =>
      cases hc : (A.labels (A.next q c) \ s).toList with
      | nil =>
        have incl : A.labels (A.next q c) ⊆ s := by simpa using hc
        have ht := A.localTest (A.next q c) f g (fun e he => agree e (incl he))
        exact (fb c).mp (ht.mpr ((gc c).mpr rfl))
      | cons z zs =>
        rw [hb,hc] at h
        exact congrArg Prod.fst (List.cons.inj h).1

theorem initial (f : E → DataBit) (q : State) (s : Finset E) (p : List Bool) :
    s ⊆ A.touched f q s p := by
  induction p generalizing q s with
  | nil => simp [touched]
  | cons b bs ih =>
    rw [touched]
    exact Subset.trans subset_union_right (ih _ _)

/-- Starting anywhere, with no simplicity hypothesis, arbitrarily padded
identical tapes imply that the shorter trace uses only the longer's labels. -/
theorem decode (q : State) (s : Finset E) (f g : E → DataBit)
    (sub : A.labels q ⊆ s) (agree : ∀ e ∈ s, f e = g e) (p r : List Bool)
    (fp : A.Valid f q p) (gr : A.Valid g q r) (len : p.length ≤ r.length)
    (a z : Tape) (same : A.code f q s p ++ a = A.code g q s r ++ z) :
    A.touched f q s p ⊆ A.touched g q s r := by
  induction p generalizing q s r with
  | nil => exact A.initial g q s r
  | cons b bs ih =>
    cases r with
    | nil => simp at len
    | cons c cs =>
      rw [Valid] at fp gr
      rw [code, code, List.append_assoc, List.append_assoc] at same
      obtain ⟨rfl,eq⟩ := A.direction q s f g sub agree b c fp.1 gr.1 _ _ same
      rw [touched, touched, ← eq]
      rw [← eq] at same gr
      obtain ⟨read, tail⟩ := unpack b f g _ _ _ same
      refine ih _ _ subset_union_left ?_ _ fp.2 gr.2 (by simpa using len) tail
      intro e he
      by_cases hs : e ∈ s
      · exact agree e hs
      · exact read e (mem_toList.mpr (mem_sdiff.mpr ⟨(mem_union.mp he).resolve_right hs, hs⟩))


/-- Count the union over a finite family of traces, with any lengths.
A trace's first edge is given by one of four slots. Its initial data and all
remaining discoveries share the same d-letter tape. -/
theorem union_bound {I : Type*} [Fintype I] (q : Fin 4 → State)
    (slot : I → Fin 4) (f : I → E → DataBit) (path : I → List Bool) (d : ℕ)
    (valid : ∀ i, A.Valid (f i) (q (slot i)) (path i))
    (size : ∀ i, (A.touched (f i) (q (slot i)) (A.labels (q (slot i))) (path i)).card ≤ d) :
    (univ.biUnion fun i => A.touched (f i) (q (slot i)) (A.labels (q (slot i))) (path i)).card
      ≤ 4 * 8^d * d := by
  classical
  let out i := A.touched (f i) (q (slot i)) (A.labels (q (slot i))) (path i)
  let raw i := chunk false (f i) (A.labels (q (slot i))) ++
      A.code (f i) (q (slot i)) (A.labels (q (slot i))) (path i)
  have short (i : I) : (raw i).length ≤ d := by
    simp only [raw, chunk, List.length_append, List.length_map, length_toList]
    rw [Nat.add_comm, A.code_length]
    exact size i
  let pad i := List.replicate (d - (raw i).length) (false,false,false)
  let key : I → Fin 4 × List.Vector Letter d := fun i =>
    (slot i, ⟨raw i ++ pad i, by
      rw [List.length_append, show (pad i).length = d - (raw i).length from List.length_replicate]
      exact Nat.add_sub_of_le (short i)⟩)
  have nesting (i j : I) (same : key i = key j) (len : (path i).length ≤ (path j).length) :
      out i ⊆ out j := by
    have eq : slot i = slot j := congrArg Prod.fst same
    have codes : raw i ++ pad i = raw j ++ pad j := congrArg (fun z => z.2.val) same
    simp only [raw,eq,List.append_assoc] at codes
    obtain ⟨read,tail⟩ := unpack false (f i) (f j) _ _ _ codes
    have hi := valid i
    simp only [out,eq] at hi ⊢
    exact A.decode _ _ _ _ Subset.rfl (fun e he => read e (mem_toList.mpr he))
      _ _ hi (valid j) len _ _ tail
  have cover (r : Fin 4 × List.Vector Letter d) :
      ∃ s : Finset E, s.card ≤ d ∧ ∀ i, key i = r → out i ⊆ s := by
    let t := univ.filter fun i => key i = r
    by_cases h : t.Nonempty
    · obtain ⟨j,hj,top⟩ := exists_max_image t (fun i => (path i).length) h
      exact ⟨out j, size j, fun i hi => nesting i j (hi.trans (mem_filter.mp hj).2.symm)
        (top i (mem_filter.mpr ⟨mem_univ i,hi⟩))⟩
    · refine ⟨∅,by simp,fun i hi => ?_⟩
      exact (h ⟨i,mem_filter.mpr ⟨mem_univ i,hi⟩⟩).elim
  choose sets small covers using cover
  have sub : (univ.biUnion out) ⊆ univ.biUnion sets := by
    intro e he
    obtain ⟨i,_,hi⟩ := mem_biUnion.mp he
    exact mem_biUnion.mpr ⟨key i, mem_univ _, covers _ i rfl hi⟩
  apply (card_le_card sub).trans
  apply (card_biUnion_le_card_mul univ sets d (fun r _ => small r)).trans
  simp [Letter,DataBit]

#print axioms code_length
#print axioms decode
#print axioms union_bound

end Machine
end FourWay
