import Std.Tactic

/- A sparse bipartite matching instance as edge permissions between a clique
   and its possible extensions. Several leaves can use the same core vertex.
   The finite vertex type has c + |H| + |Z| elements. -/
namespace NativeHost
open Classical

private theorem noStream {α : Type} (l : List α) (f : Nat → α)
    (inj : ∀ i j, f i = f j → i = j) (mem : ∀ i, f i ∈ l) : False := by
  induction l generalizing f with
  | nil => simpa using mem 0
  | cons a t ih =>
    by_cases hit : ∃ i, f i = a
    · obtain ⟨k, hk⟩ := hit
      refine ih (fun i => f (k+1+i)) (fun i j h => ?_) (fun i => ?_)
      · have := inj (k+1+i) (k+1+j) h
        omega
      · apply (List.mem_cons.mp (mem (k+1+i))).resolve_left
        intro h
        have := inj (k+1+i) k (h.trans hk.symm)
        omega
    · exact ih f inj fun i => (List.mem_cons.mp (mem i)).resolve_left
        fun h => hit ⟨i, h⟩

private theorem onto {α : Type} (l : List α) (all : ∀ a, a ∈ l)
    (f : α → α) (inj : ∀ i j, f i = f j → i = j) (a : α) : ∃ i, f i = a := by
  apply Classical.byContradiction
  intro miss
  let g := Nat.rec (motive := fun _ => α) a (fun _ x => f x)
  refine noStream l g ?_ (fun i => all (g i))
  intro i
  induction i with
  | zero =>
    intro j h
    cases j with
    | zero => rfl
    | succ j => exact False.elim (miss ⟨g j, h.symm⟩)
  | succ i ih =>
    intro j h
    cases j with
    | zero => exact False.elim (miss ⟨g i, h⟩)
    | succ j => exact congrArg Nat.succ (ih j (inj (g i) (g j) h))

variable {r c : Nat} {Z : Type}
abbrev Host (r : Nat) := Fin r → Fin r → Prop
abbrev Slot (c r : Nat) := Sum (Fin c) (Fin r)

inductive Vertex (c : Nat) (H : Host r) (Z : Type)
  | core (a : Fin c)
  | leaf (i j : Fin r) (allowed : H i j)
  | spare (z : Z)

variable {H : Host r}
open Vertex

-- For a leaf (i,j), the only variable link goes to center i j.
def adj (center : Fin r → Fin r → Fin c) (bits : Host r) (fill : Z → Fin c → Prop) :
    Vertex c H Z → Vertex c H Z → Prop
  | core a, core b => a ≠ b
  | core a, leaf i j _ | leaf i j _, core a => a = center i j → bits i j
  | leaf i j _, leaf i' j' _ => i ≠ i' ∧ j ≠ j'
  | spare z, core a | core a, spare z => fill z a
  | _, _ => False

def colour (d : Fin r) : Vertex c H Z → Slot c r
  | core a => .inl a
  | leaf i _ _ => .inr i
  | spare _ => .inr d

def Perfect (H bits : Host r) : Prop :=
  ∃ f : Fin r → Fin r, (∀ i j, f i = f j → i = j) ∧ ∀ i, H i (f i) ∧ bits i (f i)

def Clique (H : Host r) (center : Fin r → Fin r → Fin c)
    (bits : Host r) (fill : Z → Fin c → Prop) : Prop :=
  ∃ p : Slot c r → Vertex c H Z, ∀ i j, i ≠ j → adj center bits fill (p i) (p j)

-- An embedding with c+r slots saturates each colour. A spare vertex
-- sharing a row colour cannot replace that row if another row is present.
theorem projection (hr : 2 ≤ r) (center : Fin r → Fin r → Fin c)
    (bits : Host r) (fill : Z → Fin c → Prop) :
    Clique H center bits fill ↔ Perfect H bits := by
  constructor
  · rintro ⟨p, edges⟩
    let zero : Fin r := ⟨0, by omega⟩
    let one : Fin r := ⟨1, by omega⟩
    have diff : zero ≠ one := by simp [zero, one]
    have proper : ∀ u v : Vertex c H Z, adj center bits fill u v →
        colour zero u ≠ colour zero v := by
      intro u v
      cases u <;> cases v <;> simp [adj, colour]
      exact fun e _ => e
    have full : ∀ a : Slot c r, ∃ i, colour zero (p i) = a := by
      apply onto (List.ofFn (@Sum.inl (Fin c) (Fin r)) ++
        List.ofFn (@Sum.inr (Fin c) (Fin r)))
      · intro a
        cases a <;> simp [List.mem_ofFn]
      · intro i j eq
        apply Classical.byContradiction
        intro ne
        exact proper _ _ (edges i j ne) eq
    have coreHit (a : Fin c) : ∃ i, p i = core a := by
      obtain ⟨i, eq⟩ := full (.inl a)
      refine ⟨i, ?_⟩
      cases h : p i <;> simp [h, colour] at eq ⊢
      exact eq
    have leafHit (u : Fin r) : ∃ v, ∃ ok : H u v, ∃ i, p i = leaf u v ok := by
      obtain ⟨i, eq⟩ := full (.inr u)
      cases h : p i with
      | core a => simp [h, colour] at eq
      | leaf u' v ok =>
        have e : u' = u := by simpa [h, colour] using eq
        subst u'
        exact ⟨v, ok, i, h⟩
      | spare z =>
        obtain ⟨j, hj⟩ := full (.inr one)
        have ne : i ≠ j := by
          intro e
          subst j
          exact diff (by simpa [h, colour] using hj)
        have e := edges i j ne
        cases h' : p j <;> simp [h, h', adj, colour] at e hj
    let f := fun u => choose (leafHit u)
    have chosen (u : Fin r) : ∃ ok : H u (f u), ∃ i, p i = leaf u (f u) ok :=
      choose_spec (leafHit u)
    refine ⟨f, ?_, ?_⟩
    · intro u v eq
      obtain ⟨_, i, hi⟩ := chosen u
      obtain ⟨_, j, hj⟩ := chosen v
      by_cases e : i = j
      · subst j
        have key := hi.symm.trans hj
        cases key
        rfl
      · have e' := edges i j e
        rw [hi, hj] at e'
        exact False.elim (e'.2 eq)
    · intro u
      obtain ⟨ok, i, hi⟩ := chosen u
      obtain ⟨j, hj⟩ := coreHit (center u (f u))
      have ne : i ≠ j := by intro e; subst j; rw [hi] at hj; contradiction
      have h := edges i j ne
      rw [hi, hj] at h
      exact ⟨ok, h rfl⟩
  · rintro ⟨f, inj, ok⟩
    refine ⟨Sum.elim core (fun u => leaf u (f u) (ok u).1), ?_⟩
    intro i j ne
    cases i with
    | inl a =>
      cases j with
      | inl b => exact fun h => ne (congrArg Sum.inl h)
      | inr v => exact fun _ => (ok v).2
    | inr u =>
      cases j with
      | inl b => exact fun _ => (ok u).2
      | inr v =>
        have huv : u ≠ v := fun h => ne (congrArg Sum.inr h)
        exact ⟨huv, fun eq => huv (inj u v eq)⟩

#print axioms projection
end NativeHost
