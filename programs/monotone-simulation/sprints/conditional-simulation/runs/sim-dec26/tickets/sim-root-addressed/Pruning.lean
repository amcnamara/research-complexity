import Std

/- Counting frequent prefixes on equally weighted test rows.
   Each list may be generated in any order, with designated rows omitted.
   No tree has to be materialized by the circuit. -/
namespace PrefixCount

variable {V X : Type} (active : V → X → Bool)

def hits (rows : List X) (v : V) := (rows.filter (active v)).length

def load (vs : List V) (x : X) := (vs.filter (fun v => active v x)).length

theorem incidence (vs : List V) (rows : List X) :
    (vs.map (hits active rows)).sum = (rows.map (load active vs)).sum := by
  induction vs with
  | nil =>
    induction rows with
    | nil => rfl
    | cons x xs ih => simpa [load] using ih
  | cons v vs ih =>
    rw [List.map_cons, List.sum_cons, ih]
    clear ih
    induction rows with
    | nil => simp [hits]
    | cons x xs ih =>
      rw [List.map_cons, List.sum_cons, List.map_cons, List.sum_cons, ← ih]
      cases h : active v x <;>
        simp [load, hits, List.filter_cons, h] <;> omega

theorem frequent (vs : List V) (rows : List X) (a total : Nat)
    (enough : ∀ v ∈ vs, a ≤ hits active rows v)
    (budget : (rows.map (load active vs)).sum ≤ total) :
    vs.length * a ≤ total := by
  rw [← incidence] at budget
  apply Nat.le_trans _ budget
  clear budget
  induction vs with
  | nil => simp
  | cons v vs ih =>
    have h := enough v (.head _)
    have k := ih (fun w hw => enough w (.tail _ hw))
    simp only [List.map_cons, List.sum_cons, List.length_cons, Nat.succ_mul]
    omega

/- For a fixed description, call the sequence of all prefixes p.
   A boundary is an infrequent root or an infrequent child of a frequent node.
   Testing all these children is an upper bound on the visited boundary. -/
theorem survive (p : Nat → V) (n : Nat) (freq : V → Prop) (x master : X)
    (dominates : ∀ i, i ≤ n → active (p i) x = true → active (p i) master = true)
    (used : ∀ i, i ≤ n → active (p i) x = true)
    (root : ¬freq (p 0) → active (p 0) master = false)
    (edge : ∀ i, i < n → freq (p i) → ¬freq (p (i+1)) →
      active (p (i+1)) master = false) :
    ∀ i, i ≤ n → freq (p i) := by
  intro i
  induction i with
  | zero =>
    intro le
    exact Classical.byContradiction fun bad => by
      have h := dominates 0 le (used 0 le)
      rw [root bad] at h
      contradiction
  | succ i ih =>
    intro le
    exact Classical.byContradiction fun bad => by
      have h := dominates (i+1) le (used (i+1) le)
      rw [edge i le (ih (Nat.le_of_succ_le le)) bad] at h
      contradiction

#print axioms incidence
#print axioms frequent
#print axioms survive
end PrefixCount
