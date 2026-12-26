import Isolation

/- Compile against Isolation.lean at the pin in review.md.
   The elimination certificate mentions only the available input edges
   and the scopes of checks. It cannot inspect any parity right hand side. -/
namespace BottomCover
open Isolation

variable {E : Type}

/-- A row of the incidence matrix or one of the added masks hits
    exactly one of the unprocessed positions. -/
inductive Clears (rows : List (List E)) : (E → Prop) → Prop where
  | empty {u} (none : ∀ e, ¬u e) : Clears rows u
  | peel {u : E → Prop} {r : List E} {e : E}
      (available : r ∈ rows) (hit : e ∈ r) (present : u e)
      (unique : ∀ f ∈ r, u f → f = e)
      (rest : Clears rows (fun f => u f ∧ f ≠ e)) : Clears rows u

/-- A stopping set would intersect each row either never or at least twice. -/
theorem no_stopping {rows : List (List E)} {u w : E → Prop}
    (clear : Clears rows u) (sub : ∀ e, w e → u e)
    (stops : ∀ r ∈ rows, ∀ e ∈ r, w e → ∃ f ∈ r, f ≠ e ∧ w f) :
    ∀ e, ¬w e := by
  induction clear with
  | empty none => exact fun e h => none e (sub e h)
  | @peel u r e member hit _ uniq _ ih =>
    have outside : ¬w e := by
      intro h
      obtain ⟨f, hf, diff, wf⟩ := stops r member e hit h
      exact diff (uniq f hf (sub f wf))
    apply ih
    intro f wf
    exact ⟨sub f wf, fun eq => outside (eq ▸ wf)⟩

/-- The outer quantifiers fix the graph and a list of scopes.
    Each passing choice of right hand sides has its own common witness. -/
theorem all_words (edges : E → Prop) (rows : List (List E))
    (clear : Clears rows edges)
    (checks : List (Check E)) (same : checks.map Check.scope = rows)
    (d : Domains E) (inside : ∀ e, d e true → edges e)
    (ok : ∀ c ∈ checks, Supported d c)
    (live : ∀ e, ∃ b, d e b) :
    ∃ x : E → Bool, (∀ e, x e = true → edges e) ∧ ∀ c ∈ checks, Holds c x := by
  have fixed : ∀ e, ¬ Free d e := by
    refine no_stopping clear (fun e h => inside e h.2) ?_
    intro r hr e he free
    rw [← same] at hr
    obtain ⟨c, hc, eq⟩ := List.mem_map.mp hr
    subst r
    exact second (ok c hc) he free
  let x : E → Bool := fun e => Classical.choose (live e)
  have hx (e) : d e (x e) := Classical.choose_spec (live e)
  refine ⟨x, fun e h => inside e (h ▸ hx e), ?_⟩
  intro c hc
  obtain ⟨y, hy, dy⟩ := (ok c hc).guard
  have eq : weight x c.scope = weight y c.scope :=
    weight_same (fun e h => determined (fixed e) (hx e) (dy e h))
  unfold Holds at hy ⊢
  rw [eq]
  exact hy

#print axioms no_stopping
#print axioms all_words
end BottomCover
