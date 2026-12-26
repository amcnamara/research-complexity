import Std

/- A selector is a star centre. A panel has one vertex per live host edge.
   The proof works on unsorted vertex lists. Extra isolated vertices are
   omitted since they cannot occur in a clique of size at least two. -/
namespace StarTest

inductive Vertex (S P E : Type) where
  | pad (i : Nat)
  | hub (s : S)
  | edge (p : P) (e : E)

variable {S P E : Type} {h : Nat}
open Vertex

abbrev V (S P E : Type) := Vertex S P E

def pads : V S P E → Option Nat
  | pad i => some i
  | _ => none

def hubs : V S P E → Option S
  | hub s => some s
  | _ => none

def rows : V S P E → Option (P × E)
  | edge p e => some (p,e)
  | _ => none

private theorem sizes (xs : List (V S P E)) :
    xs.length = (xs.filterMap pads).length + (xs.filterMap hubs).length +
      (xs.filterMap rows).length := by
  induction xs with
  | nil => rfl
  | cons a xs ih =>
    cases a <;> simp [pads, rows, hubs, List.filterMap_cons] <;> omega

private theorem capacity (xs available : List Nat) (unique : xs.Nodup)
    (mem : ∀ i ∈ xs, i ∈ available) : xs.length ≤ available.length := by
  induction xs generalizing available with
  | nil => simp
  | cons x xs ih =>
    obtain ⟨out,nd⟩ := List.nodup_cons.mp unique
    have inA := mem x (by simp)
    have step := ih (available.erase x) nd (fun y hy =>
      (List.mem_erase_of_ne (by intro e; exact out (e ▸ hy) : y ≠ x)).mpr
        (mem y (by simp [hy])))
    have positive : 0 < available.length := by
      cases available <;> simp_all
    rw [List.length_erase_of_mem inA] at step
    simp only [List.length_cons]
    omega

private theorem across {α : Type} {r : α → α → Prop} {x y : α}
    {xs : List α} (p : xs.Pairwise r) (hx : x ∈ xs) (hy : y ∈ xs) (ne : x ≠ y) :
    r x y ∨ r y x := by
  induction xs with
  | nil => simp at hx
  | cons z zs ih =>
    obtain ⟨first,tail⟩ := List.pairwise_cons.mp p
    rcases List.mem_cons.mp hx with rfl | a
    · exact Or.inl (first _ ((List.mem_cons.mp hy).resolve_left (Ne.symm ne)))
    rcases List.mem_cons.mp hy with rfl | b
    · exact Or.inr (first _ a)
    exact ih tail a b

variable (left right : E → Fin h) (flag : S → P → E → Prop)

def compatible (a b : E) : Prop := left a ≠ left b ∧ right a ≠ right b

def adjacent : V S P E → V S P E → Prop
  | pad i, pad j => i ≠ j
  | pad _, _ | _, pad _ => True
  | hub _, hub _ => False
  | hub s, edge p e | edge p e, hub s => flag s p e
  | edge p e, edge q f => p = q ∧ compatible left right e f

def proper (b : Nat) : V S P E → Prop
  | pad i => i < b
  | _ => True

def large (b : Nat) : Prop :=
  ∃ xs : List (V S P E), (∀ v ∈ xs, proper b v) ∧
    xs.Pairwise (adjacent left right flag) ∧ b + 1 + h ≤ xs.length

def accepts : Prop :=
  ∃ (s : S) (p : P) (es : List E), es.length = h ∧ es.Pairwise (compatible left right) ∧
    ∀ e ∈ es, flag s p e

theorem extract (b : Nat) (pos : 0 < h) (yes : large left right flag b) :
    accepts left right flag := by
  obtain ⟨xs, valid, pair, size⟩ := yes
  have boundP : (xs.filterMap pads).length ≤ b := by
    have nd : (xs.filterMap pads).Nodup := by
      apply pair.filterMap
      intro a c ac i hi j hj
      cases a <;> cases c <;> simp_all [pads, adjacent]
    have le := capacity _ (List.range b) nd (by
      intro i hi
      obtain ⟨v,hv,eq⟩ := List.mem_filterMap.mp hi
      have ok := valid v hv
      cases v <;> simp_all [pads, proper])
    simpa using le
  have single : (xs.filterMap hubs).Pairwise (fun _ _ => False) := by
    apply pair.filterMap
    intro a c ac s hs t ht
    cases a <;> cases c <;> simp_all [hubs, adjacent]
  have boundH : (xs.filterMap hubs).length ≤ 1 := by
    cases eq : xs.filterMap hubs with
    | nil => simp
    | cons s ss =>
      rw [eq] at single
      cases ss with
      | nil => simp
      | cons z zs => exact False.elim ((List.pairwise_cons.mp single).1 z (by simp))
  have same : (xs.filterMap rows).Pairwise
      (fun u v => u.1 = v.1 ∧ compatible left right u.2 v.2) := by
    apply pair.filterMap
    intro a c ac i hi j hj
    cases a <;> cases c <;> simp [rows] at hi hj
    subst i
    subst j
    exact ac
  have boundE : (xs.filterMap rows).length ≤ h := by
    let f (v : P × E) := (left v.2).val
    have nd : ((xs.filterMap rows).map f).Nodup := by
      apply List.pairwise_map.mpr
      apply same.imp
      intro a c y eq
      exact y.2.1 (Fin.ext eq)
    have le := capacity _ (List.range h) nd (by
      intro i hi
      obtain ⟨a,_,rfl⟩ := List.mem_map.mp hi
      exact List.mem_range.mpr (left a.2).isLt)
    simpa using le
  have count := sizes xs
  have exactE : (xs.filterMap rows).length = h := by omega
  obtain ⟨s, hs⟩ : ∃ s, s ∈ xs.filterMap hubs := by
    cases eq : xs.filterMap hubs with
    | nil => simp only [eq, List.length_nil] at count; omega
    | cons s ss => exact ⟨s, by simp⟩
  have center : hub s ∈ xs := by
    obtain ⟨v,hv,e⟩ := List.mem_filterMap.mp hs
    cases v <;> simp_all [hubs]
  obtain ⟨p, group⟩ : ∃ p, ∀ u ∈ xs.filterMap rows, u.1 = p := by
    cases eq : xs.filterMap rows with
    | nil => simp [eq] at exactE; omega
    | cons u us =>
      rw [eq] at same
      refine ⟨u.1, ?_⟩
      intro v hv
      rcases List.mem_cons.mp hv with rfl | hv
      · rfl
      exact ((List.pairwise_cons.mp same).1 v hv).1.symm
  refine ⟨s,p,(xs.filterMap rows).map Prod.snd, by simpa using exactE,
    List.pairwise_map.mpr (same.imp fun x => x.2), ?_⟩
  intro e he
  obtain ⟨⟨q,e⟩,hm,rfl⟩ := List.mem_map.mp he
  have : q = p := group _ hm
  subst q
  have row : edge p e ∈ xs := by
    obtain ⟨v,hv,eq⟩ := List.mem_filterMap.mp hm
    cases v <;> simp_all [rows]
  exact (across pair center row (by simp)).elim id id

theorem build (b : Nat) (ok : accepts left right flag) : large left right flag b := by
  obtain ⟨s,p,es,len,matchEdges,enabled⟩ := ok
  let f : Nat → V S P E := pad
  let g : E → V S P E := edge p
  refine ⟨hub s :: (es.map g ++ (List.range b).map f), ?_, ?_, ?_⟩
  · intro v hv
    rcases List.mem_cons.mp hv with rfl | rest
    · exact True.intro
    rcases List.mem_append.mp rest with edgeMem | padMem
    · obtain ⟨i,_,rfl⟩ := List.mem_map.mp edgeMem
      exact True.intro
    · obtain ⟨i,small,rfl⟩ := List.mem_map.mp padMem
      exact List.mem_range.mp small
  · apply List.pairwise_cons.mpr
    constructor
    · intro v hv
      rcases List.mem_append.mp hv with edgeMem | padMem
      · obtain ⟨i,mem,rfl⟩ := List.mem_map.mp edgeMem
        exact enabled i mem
      · obtain ⟨i,_,rfl⟩ := List.mem_map.mp padMem
        exact True.intro
    apply List.pairwise_append.mpr
    refine ⟨List.pairwise_map.mpr (matchEdges.imp (fun h => ⟨rfl,h⟩)),
            List.pairwise_map.mpr List.nodup_range, ?_⟩
    intro a ha c hc
    obtain ⟨_,_,rfl⟩ := List.mem_map.mp ha
    obtain ⟨_,_,rfl⟩ := List.mem_map.mp hc
    exact True.intro
  · simp only [List.length_cons, List.length_append, List.length_map, List.length_range]
    omega

theorem stars (b : Nat) (pos : 0 < h) :
    large left right flag b ↔ accepts left right flag :=
  ⟨extract left right flag b pos, build left right flag b⟩

#print axioms extract
#print axioms build
#print axioms stars
end StarTest
