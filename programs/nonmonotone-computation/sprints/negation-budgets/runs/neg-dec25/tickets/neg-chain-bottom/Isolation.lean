import Std

/-! Soundness for one fixed sequence of masks. Supports are the semantic
    condition at stabilization, including a nonempty tuple for each check.
    The base graph and the covering list are supplied externally. -/

namespace Isolation

variable {E : Type}
abbrev Domains (E : Type) := E → Bool → Prop

def Free (d : Domains E) (e : E) : Prop := d e false ∧ d e true

def weight (x : E → Bool) : List E → Nat
  | [] => 0
  | e :: es => (x e).toNat + weight x es

theorem weight_same {x y : E → Bool} {s : List E}
    (agree : ∀ e ∈ s, x e = y e) : weight x s = weight y s := by
  induction s with
  | nil => rfl
  | cons a t ih =>
    simp only [weight, agree a (by simp), ih (fun e h => agree e (List.mem_cons_of_mem a h))]

/-- At a prescribed parity two tuples cannot differ at just one position. -/
theorem parity_unique {s : List E} {x y : E → Bool} {e : E}
    (simple : s.Nodup) (inside : e ∈ s)
    (other : ∀ f ∈ s, f ≠ e → x f = y f)
    (parity : weight x s % 2 = weight y s % 2) : x e = y e := by
  induction s with
  | nil => contradiction
  | cons a t ih =>
    obtain ⟨out, rest⟩ := List.nodup_cons.mp simple
    simp only [weight] at parity
    by_cases same : a = e
    · subst a
      have h : weight x t = weight y t :=
        weight_same (fun f hf => other f (List.mem_cons_of_mem e hf)
          (fun he => out (he ▸ hf)))
      cases hx : x e <;> cases hy : y e <;> simp [hx, hy, h] at parity ⊢ <;> omega
    · have h := other a (by simp) same
      exact ih rest ((List.mem_cons.mp inside).resolve_left (Ne.symm same))
        (fun f hf => other f (List.mem_cons_of_mem a hf)) (by rw [h] at parity; omega)

structure Check (E : Type) where
  scope : List E
  simple : scope.Nodup
  -- none for exactly one, some p for parity p
  rhs : Option Bool

def Holds (c : Check E) (x : E → Bool) : Prop :=
  match c.rhs with
  | none => weight x c.scope = 1
  | some p => weight x c.scope % 2 = p.toNat

def Tuple (d : Domains E) (c : Check E) (x : E → Bool) :=
  Holds c x ∧ ∀ e ∈ c.scope, d e (x e)

structure Supported (d : Domains E) (c : Check E) : Prop where
  guard : ∃ x, Tuple d c x
  site : ∀ e ∈ c.scope, ∀ v, d e v → ∃ x, Tuple d c x ∧ x e = v

theorem determined {d : Domains E} {e : E} (fixed : ¬ Free d e)
    {a b : Bool} (ha : d e a) (hb : d e b) : a = b := by
  cases a <;> cases b
  · rfl
  · exact False.elim (fixed ⟨ha, hb⟩)
  · exact False.elim (fixed ⟨hb, ha⟩)
  · rfl

/-- No single free edge in a supported vertex check or parity check. -/
theorem second {d : Domains E} {c : Check E} {e : E} (support : Supported d c)
    (atSite : e ∈ c.scope) (openE : Free d e) :
    ∃ f ∈ c.scope, f ≠ e ∧ Free d f := by
  obtain ⟨x, ⟨hx, dx⟩, ex⟩ := support.site e atSite false openE.1
  obtain ⟨y, ⟨hy, dy⟩, ey⟩ := support.site e atSite true openE.2
  have hp : weight x c.scope % 2 = weight y c.scope % 2 := by
    unfold Holds at hx hy
    cases h : c.rhs <;> simp [h] at hx hy <;> rw [hx, hy]
  apply Classical.byContradiction
  intro fail
  have eq := parity_unique c.simple atSite
    (fun f hf ne => determined (fun free => fail ⟨f,hf,ne,free⟩) (dx f hf) (dy f hf)) hp
  simp [ex, ey] at eq

/-- Move from the first edge to any other in the same base class. -/
inductive Chain (b : Domains E) (vertices : List (Check E)) (root : E) : E → Prop
  | start : Chain b vertices root root
  | next {e f : E} {c : Check E} (prev : Chain b vertices root e)
      (hc : c ∈ vertices) (here : e ∈ c.scope)
      (only : ∀ g ∈ c.scope, g ≠ e → Free b g → g = f) : Chain b vertices root f

variable {b d : Domains E} {vertices : List (Check E)}
def Sub (d b : Domains E) := ∀ e v, d e v → b e v

theorem follow {root f : E} (sub : Sub d b)
    (ok : ∀ c ∈ vertices, Supported d c) (path : Chain b vertices root f)
    (openRoot : Free d root) : Free d f := by
  induction path with
  | start => exact openRoot
  | next _ hc here only ih =>
    obtain ⟨g, hg, ne, free⟩ := second (ok _ hc) here ih
    rw [← only g hg ne ⟨sub g _ free.1, sub g _ free.2⟩]
    exact free

/-- Each mask hits the remaining union once, removing just its class.
    The conclusion also allows unused trailing masks. Only scopes matter. -/
inductive Isolates (b : Domains E) (vertices : List (Check E)) :
    List (Check E) → (E → Prop) → Prop
  | done {u masks} (empty : ∀ e, ¬u e) : Isolates b vertices masks u
  | step {u v : E → Prop} {mask : Check E} {masks : List (Check E)} {hit : E}
      (here : hit ∈ mask.scope)
      (single : ∀ f ∈ mask.scope, f ≠ hit → ¬u f)
      (remove : ∀ f, u f → v f ∨ Chain b vertices f hit)
      (tail : Isolates b vertices masks v) : Isolates b vertices (mask :: masks) u

theorem rigid {masks : List (Check E)} {u : E → Prop} (sub : Sub d b)
    (ok : ∀ c ∈ vertices, Supported d c) (cover : Isolates b vertices masks u)
    (tests : ∀ c ∈ masks, Supported d c) (within : ∀ e, Free d e → u e) :
    ∀ e, ¬Free d e := by
  induction cover with
  | done empty => exact fun e h => empty e (within e h)
  | step here single remove _ ih =>
    apply ih (fun c hc => tests c (List.mem_cons_of_mem _ hc))
    intro f free
    apply (remove f (within f free)).resolve_right
    intro path
    obtain ⟨g,hg,ne,h⟩ := second (tests _ (by simp)) here (follow sub ok path free)
    exact single g hg ne (within g h)

/-- A passing branch of a covering schedule gives a single common witness. -/
theorem witness {masks : List (Check E)} (sub : Sub d b)
    (ok : ∀ c ∈ vertices, Supported d c)
    (cover : Isolates b vertices masks (Free b))
    (tests : ∀ c ∈ masks, Supported d c)
    (live : ∀ e, ∃ v, d e v) :
    ∃ x, (∀ e, b e (x e)) ∧ (∀ c ∈ vertices, Holds c x) := by
  have fixed := rigid sub ok cover tests (fun e h => ⟨sub e _ h.1, sub e _ h.2⟩)
  let x := fun e => Classical.choose (live e)
  have hx : ∀ e, d e (x e) := fun e => Classical.choose_spec (live e)
  refine ⟨x, fun e => sub e _ (hx e), ?_⟩
  intro c hc
  obtain ⟨y, hy, dy⟩ := (ok c hc).guard
  have eq : weight x c.scope = weight y c.scope :=
    weight_same (fun e h => determined (fixed e) (hx e) (dy e h))
  unfold Holds at *
  rw [eq]
  exact hy

end Isolation

#print axioms Isolation.second
#print axioms Isolation.rigid
#print axioms Isolation.witness
