import Std.Tactic

/-!
Adaptive binary questions. Each question is supplied the preceding bits,
latest first, and the graph. The output list is in chronological order.
The second graph is used only at the particular question being compared
in 'flipOn'. An earlier difference may have changed the actual question.
-/
namespace Refresh
variable {G : Type}

abbrev Ask (G : Type) := List Bool → G → Bool

def answers (g : G) : List Bool → List (Ask G) → List Bool
  | _, [] => []
  | y, q::qs => q y g :: answers g (q y g :: y) qs

def flipOn (g h : G) (b : Bool) : List Bool → List (Ask G) → Prop
  | _, [] => False
  | y, q::qs => (q y g = b ∧ q y h ≠ b) ∨ flipOn g h b (q y g :: y) qs

theorem change {g h : G} {b : Bool} {y : List Bool} {qs : List (Ask G)}
    (e : flipOn g h b y qs) : answers g y qs ≠ answers h y qs := by
  induction qs generalizing y with
  | nil => exact False.elim e
  | cons q qs ih =>
    intro eq
    rw [answers, answers, List.cons.injEq] at eq
    rcases e with now | later
    · exact now.2 (eq.1.symm.trans now.1)
    · exact ih later (by rw [eq.1] at *; exact eq.2)

/-- At the first difference there is a lost yes in one orientation. -/
theorem cover {g h : G} {y : List Bool} {qs : List (Ask G)}
    (e : answers g y qs ≠ answers h y qs) :
    flipOn g h true y qs ∨ flipOn h g true y qs := by
  induction qs generalizing y with
  | nil => exact False.elim (e rfl)
  | cons q qs ih =>
    by_cases same : q y g = q y h
    · rw [answers, answers, same] at e
      have later : answers g (q y h :: y) qs ≠ answers h (q y h :: y) qs :=
        fun eq => e (congrArg (List.cons _) eq)
      rw [flipOn, flipOn, same]
      exact (ih later).elim (fun f => .inl (.inr f)) (fun f => .inr (.inr f))
    · rw [flipOn, flipOn]
      cases l : q y g <;> cases r : q y h <;> simp_all

/- A finite rational joint distribution, represented with multiplicities. -/
variable {X : Type}

noncomputable def n (xs : List X) (P : X → Prop) : Nat := by
  classical
  exact xs.countP (fun x => decide (P x))

theorem mono (xs : List X) (P Q : X → Prop) (h : ∀ x, P x → Q x) :
    n xs P ≤ n xs Q := by
  classical
  apply List.countP_mono_left
  simpa using fun (x : X) (_ : x ∈ xs) => h x

theorem either (xs : List X) (P Q R : X → Prop) (h : ∀ x, P x → Q x ∨ R x) :
    n xs P ≤ n xs Q + n xs R := by
  classical
  induction xs with
  | nil => simp [n]
  | cons x xs ih =>
    have hx := h x
    simp only [n, List.countP_cons, decide_eq_true_eq] at ih ⊢
    split <;> split <;> split <;> try omega
    rename_i p nq nr
    exact False.elim ((hx p).elim nq nr)

def lost (qs : List (Ask G)) (a : G × G) := flipOn a.1 a.2 true [] qs
def differ (qs : List (Ask G)) (a : G × G) := answers a.1 [] qs ≠ answers a.2 [] qs

theorem symmetric (xs : List (G × G)) (qs : List (Ask G))
    (symm : (xs.map Prod.swap).Perm xs) : n xs (differ qs) ≤ 2 * n xs (lost qs) := by
  classical
  have f : n xs (lost qs ∘ Prod.swap) = n xs (lost qs) := by
    have p := symm.countP_eq (fun x => decide (lost qs x))
    rw [List.countP_map] at p
    exact p
  have le := either xs (differ qs) (lost qs) (lost qs ∘ Prod.swap) (fun _ => cover)
  omega

abbrev Row (G : Type) := G × List G
def pairs (rows : List (Row G)) := rows.flatMap (fun r => r.2.map (Prod.mk r.1))

theorem integrate (rows : List (Row G)) (P : G → Prop) (R : G × G → Prop)
    (lower : ∀ r ∈ rows, P r.1 → r.2.length ≤ 2 * n r.2 (fun h => R (r.1,h))) :
    n (pairs rows) (P ∘ Prod.fst) ≤ 2 * n (pairs rows) R := by
  classical
  induction rows with
  | nil => simp [pairs,n]
  | cons r rs ih =>
    have l := lower r (by simp)
    have t := ih (fun a ha => lower a (List.mem_cons_of_mem _ ha))
    simp only [n, pairs, List.flatMap_cons, List.countP_append, List.countP_map,
      Function.comp_def] at t l ⊢
    by_cases e : P r.1
    · specialize l e
      simp only [e, decide_true, List.countP_true] at *
      omega
    · simp only [e, decide_false, List.countP_false, Function.const]
      omega

/-- If refresh makes a frozen no become a yes at least half of the time
    on each large bad row, its prevalence is limited by certificate damage.
    Neither the questions nor their certificates need be independent of g. -/
theorem denseBound (rows : List (Row G)) (qs : List (Ask G)) (bad small : G → Prop)
    (symm : ((pairs rows).map Prod.swap).Perm (pairs rows))
    (half : ∀ r ∈ rows, bad r.1 → ¬ small r.1 →
      r.2.length ≤ 2 * n r.2 (fun h => flipOn r.1 h false [] qs)) :
    n (pairs rows) (bad ∘ Prod.fst) ≤
      n (pairs rows) (small ∘ Prod.fst) + 4 * n (pairs rows) (lost qs) := by
  let good := fun g => bad g ∧ ¬ small g
  have b := either (pairs rows) (bad ∘ Prod.fst) (small ∘ Prod.fst) (good ∘ Prod.fst)
    (fun x h => (Classical.em (small x.1)).elim Or.inl (fun s => .inr ⟨h,s⟩))
  have g := integrate rows good (fun x => flipOn x.1 x.2 false [] qs)
    (fun r hr p => half r hr p.1 p.2)
  have c := mono (pairs rows) (fun x => flipOn x.1 x.2 false [] qs)
    (differ qs) (fun _ => change)
  have d := symmetric (pairs rows) qs symm
  omega

#print axioms denseBound
end Refresh
