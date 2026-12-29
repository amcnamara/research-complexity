import Std

/- Deterministic exact vertex queries. The address and reply types can be
   arbitrary. The depth bound counts repeated and adaptive reads. -/
namespace BoundaryQueries

inductive Tree (Q A : Type) where
  | leaf (value : Bool)
  | ask (site : Q) (next : A → Tree Q A)

variable {Q A W : Type}

def run (x : Q → A) : Tree Q A → List Q × Bool
  | .leaf b => ([], b)
  | .ask q k =>
    let tail := run x (k (x q))
    (q :: tail.1, tail.2)

def patch (p : Q → Option A) (x : Q → A) (q : Q) : A :=
  match p q with
  | none => x q
  | some v => v

/-- Supply fixed answers at overwritten sites and charge every other query. -/
def restrict (p : Q → Option A) : Tree Q A → Tree Q A
  | .leaf b => .leaf b
  | .ask q k =>
    match p q with
    | some v => restrict p (k v)
    | none => .ask q (fun a => restrict p (k a))

theorem simulate (p : Q → Option A) (x : Q → A) (t : Tree Q A) :
    (run x (restrict p t)).2 = (run (patch p x) t).2 ∧
    (run x (restrict p t)).1.length ≤ (run (patch p x) t).1.length := by
  induction t with
  | leaf b => exact ⟨rfl, Nat.le_refl _⟩
  | ask q k ih =>
    cases h : p q with
    | none =>
      have eq : patch p x q = x q := by simp [patch, h]
      simp only [restrict, h, run, eq, List.length_cons]
      exact ⟨(ih (x q)).1, Nat.succ_le_succ (ih (x q)).2⟩
    | some v =>
      have eq : patch p x q = v := by simp [patch, h]
      simp only [restrict, h, run, eq, List.length_cons]
      exact ⟨(ih v).1, Nat.le.step (ih v).2⟩

/-- Every promised input can be patched to a promised input with the same
    target and one publicly known valid answer. -/
theorem eliminate (domain : (Q → A) → Prop) (target : (Q → A) → Bool)
    (valid : (Q → A) → W → Prop) (p : Q → Option A) (w : W)
    (hp : ∀ x, domain x → domain (patch p x) ∧
      target (patch p x) = target x ∧ valid (patch p x) w)
    (read : W → Tree Q A) (budget : Nat)
    (hr : ∀ x, domain x → ∀ a, valid x a →
      (run x (read a)).2 = target x ∧ (run x (read a)).1.length ≤ budget) :
    ∃ t : Tree Q A, ∀ x, domain x →
      (run x t).2 = target x ∧ (run x t).1.length ≤ budget := by
  refine ⟨restrict p (read w), ?_⟩
  intro x hx
  obtain ⟨hd, ht, hw⟩ := hp x hx
  obtain ⟨hb, hc⟩ := hr _ hd w hw
  obtain ⟨hs, hl⟩ := simulate p x (read w)
  exact ⟨hs.trans (hb.trans ht), Nat.le_trans hl hc⟩

theorem transcript (t : Tree Q A) (x y : Q → A)
    (agree : ∀ q ∈ (run x t).1, x q = y q) :
    (run x t).2 = (run y t).2 := by
  induction t with
  | leaf b => rfl
  | ask q k ih =>
    simp only [run, List.mem_cons] at agree ⊢
    rw [← agree q (.inl rfl)]
    exact ih (x q) (fun i hi => agree i (.inr hi))

private theorem length_bound [DecidableEq Q] {sites reads : List Q}
    (nd : sites.Nodup) (sub : sites ⊆ reads) : sites.length ≤ reads.length := by
  induction sites generalizing reads with
  | nil => exact Nat.zero_le _
  | cons a xs ih =>
    obtain ⟨hn, ht⟩ := List.nodup_cons.mp nd
    have mem : a ∈ reads := sub (by simp)
    have tail : xs ⊆ reads.erase a := by
      intro q hq
      have ne : q ≠ a := fun h => hn (h ▸ hq)
      exact (List.mem_erase_of_ne ne).mpr (sub (List.mem_cons_of_mem _ hq))
    have bound := ih ht tail
    rw [List.length_erase_of_mem mem] at bound
    cases reads with
    | nil => contradiction
    | cons => simpa using Nat.succ_le_succ bound

/-- Once a common valid answer is fixed, each distinct sensitive site must
    appear on the very same baseline transcript. -/
theorem sensitive [DecidableEq Q] (t : Tree Q A) (x : Q → A)
    (sites : List Q) (nd : sites.Nodup)
    (changes : ∀ q ∈ sites, ∃ y : Q → A,
      (∀ i, i ≠ q → x i = y i) ∧ (run x t).2 ≠ (run y t).2) :
    sites.length ≤ (run x t).1.length := by
  apply length_bound nd
  intro q hq
  obtain ⟨y, same, diff⟩ := changes q hq
  apply Classical.byContradiction
  intro h
  exact diff (transcript t x y (fun i hi => same i (fun e => h (e ▸ hi))))

/-- For a fixed supplied address, opposite decisions with a common reply at
    each individual site force a second query somewhere. -/
theorem two_probes (t : Tree Q A) (ok : (Q → A) → Prop) (site : Q)
    (overlap : ∀ q, ∃ x y, ok x ∧ ok y ∧ x q = y q ∧
      (run x t).2 ≠ (run y t).2) :
    ∃ x, ok x ∧ 2 ≤ (run x t).1.length := by
  cases t with
  | leaf b =>
    obtain ⟨_, _, _, _, _, h⟩ := overlap site
    exact False.elim (h rfl)
  | ask q k =>
    obtain ⟨x, y, hx, _, reply, diff⟩ := overlap q
    refine ⟨x, hx, ?_⟩
    simp only [run, ← reply] at diff ⊢
    cases hk : k (x q) with
    | leaf b => rw [hk] at diff; exact False.elim (diff rfl)
    | ask a next => simp [run]

#print axioms two_probes
#print axioms simulate
#print axioms eliminate
#print axioms sensitive

end BoundaryQueries
