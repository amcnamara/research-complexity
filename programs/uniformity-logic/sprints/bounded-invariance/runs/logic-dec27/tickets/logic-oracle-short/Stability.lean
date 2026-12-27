import Std.Tactic

/- Increasing-length processing and replay of nested addresses.
   Use one condition P for the block literals already fixed. The lists
   in this file are finite. Accessible summaries see earlier bits. -/
namespace ShortStability

abbrev History := List Bool
abbrev Ask (G : Type) := History → G → Bool
abbrev Pred (G : Type) := G → Prop
abbrev Cost (G : Type) := Pred G → Nat → Prop

variable {G X V : Type}

def run (g : G) : List (Ask G) → History → History
  | [], ys => ys
  | q :: qs, ys => run g qs (q ys g :: ys)

/-- Yes has a fixed path. No is forced only on the legal backgrounds. -/
def record (legal P : Pred G) (r : G → Bool) : Bool → Prop
  | true => ∀ x, P x → r x = true
  | false => ∀ x, P x → legal x → r x = false

def locked (legal P : Pred G) : List (Ask G) → History → Prop
  | [], _ => True
  | q :: qs, ys => ∃ b, record legal P (q ys) b ∧ locked legal P qs (b :: ys)

/-- The local positive-certificate premise. A valid budget is an upper
    bound, so adding no literals may also consume the full step charge. -/
def payable (legal : Pred G) (cost : Cost G) (T : Nat) (q : Ask G) :=
  ∀ (ys : History) P n, cost P n → (∃ x, P x ∧ legal x ∧ q ys x = true) →
  ∃ P', cost P' (n+T) ∧ (∀ x, P' x → P x) ∧ (∀ x, P' x → q ys x = true)

theorem strengthen {legal P P' : Pred G} (sub : ∀ x, P' x → P x)
    {qs : List (Ask G)} {ys} (h : locked legal P qs ys) : locked legal P' qs ys := by
  induction qs generalizing ys with
  | nil => trivial
  | cons q qs ih =>
    obtain ⟨b, frozen, rest⟩ := h
    refine ⟨b, ?_, ih rest⟩
    cases b with
    | false => exact fun x hx hleg => frozen x (sub x hx) hleg
    | true => exact fun x hx => frozen x (sub x hx)

theorem lockAll (T : Nat) (legal : Pred G) (cost : Cost G)
    (weaken : ∀ P n, cost P n → cost P (n+T))
    (qs : List (Ask G)) (pay : ∀ q ∈ qs, payable legal cost T q)
    (ys : History) (P : Pred G) (n : Nat) (ok : cost P n) :
    ∃ P', cost P' (n+qs.length*T) ∧ (∀ x, P' x → P x) ∧ locked legal P' qs ys := by
  induction qs generalizing P n ys with
  | nil => exact ⟨P, by simpa using ok, fun _ a => a, trivial⟩
  | cons q qs ih =>
    have one : ∃ b P₁, cost P₁ (n+T) ∧ (∀ x, P₁ x → P x) ∧ record legal P₁ (q ys) b := by
      by_cases accept : ∃ x, P x ∧ legal x ∧ q ys x = true
      · obtain ⟨P₁, c, s, p⟩ := pay q List.mem_cons_self ys P n ok accept
        exact ⟨true, P₁, c, s, p⟩
      · refine ⟨false, P, weaken _ _ ok, fun _ h => h, ?_⟩
        intro x hx leg
        cases hb : q ys x with
        | false => rfl
        | true => exact False.elim (accept ⟨x, hx, leg, hb⟩)
    obtain ⟨b, P₁, c, sub, lockedBit⟩ := one
    obtain ⟨P₂, c₂, sub₂, frozen⟩ :=
      ih (fun r hr => pay r (List.mem_cons_of_mem _ hr)) (b::ys) P₁ (n+T) c
    refine ⟨P₂, ?_, fun x hx => sub x (sub₂ x hx), b, ?_, frozen⟩
    · rw [List.length_cons, Nat.succ_mul, show n+(qs.length*T + T) = n+T+qs.length*T by omega]
      exact c₂
    · cases b with
      | false => exact fun x hx lx => lockedBit x (sub₂ x hx) lx
      | true => exact fun x hx => lockedBit x (sub₂ x hx)

def badCount (xs : List X) (test : X → Bool) := xs.countP test

theorem charge (xs : List X) (f g h : X → Bool)
    (step : ∀ x ∈ xs, f x = true → g x = true ∨ h x = true) :
    badCount xs f ≤ badCount xs g + badCount xs h := by
  induction xs with
  | nil => simp [badCount]
  | cons a xs ih =>
    have one := step a List.mem_cons_self
    have rest := ih (fun x hx => step x (List.mem_cons_of_mem _ hx))
    simp only [badCount, List.countP_cons] at rest ⊢
    cases eq : f a with
    | false => simp only [Bool.false_eq_true, if_false]; omega
    | true =>
      rcases one eq with e | e
      · simp only [e, if_true]; omega
      · simp only [e, if_true]; omega

/-- Restricted negatives use the path lemma for this estimate.
    Unrestricted addresses are constant on the current block. -/
def rare (legal P : Pred G) (B : Nat) (xs : List X) (put : X → G) (q : Ask G) :=
  ∀ ys, record legal P (q ys) false →
    badCount xs (fun x => q ys (put x)) * B ≤ xs.length

theorem replay (legal P : Pred G) (a : G) (base : legal a) (ha : P a)
    (B : Nat) (xs : List X) (put : X → G) (keep : ∀ x ∈ xs, P (put x))
    (qs : List (Ask G)) (thin : ∀ q ∈ qs, rare legal P B xs put q)
    (ys : History) (frozen : locked legal P qs ys) :
    badCount xs (fun x => decide (run (put x) qs ys ≠ run a qs ys)) * B ≤
      qs.length * xs.length := by
  induction qs generalizing ys with
  | nil => simp [badCount, run]
  | cons q qs ih =>
    obtain ⟨b, recd, rest⟩ := frozen
    have agrees : q ys a = b := by
      cases b with
      | false => exact recd a ha base
      | true => exact recd a ha
    have err : badCount xs (fun x => decide (q ys (put x) ≠ b)) * B ≤ xs.length := by
      cases b with
      | false => simpa using thin q List.mem_cons_self ys recd
      | true =>
        have zero : badCount xs (fun x => decide (q ys (put x) ≠ true)) = 0 := by
          by_cases pos : 0 < badCount xs (fun x => decide (q ys (put x) ≠ true))
          · obtain ⟨x,hx,neq⟩ := List.countP_pos_iff.mp pos
            exact False.elim (of_decide_eq_true neq (recd (put x) (keep x hx)))
          · omega
        rw [zero, Nat.zero_mul]
        exact Nat.zero_le _
    have tail := ih (fun r hr => thin r (List.mem_cons_of_mem _ hr)) (b::ys) rest
    have both := charge xs
      (fun x => decide (run (put x) (q::qs) ys ≠ run a (q::qs) ys))
      (fun x => decide (q ys (put x) ≠ b))
      (fun x => decide (run (put x) qs (b::ys) ≠ run a qs (b::ys)))
      (by
        intro x _ diff
        by_cases bit : q ys (put x) = b
        · exact Or.inr (by simpa only [run, agrees, bit] using diff)
        · exact Or.inl (decide_eq_true bit))
    have bound := Nat.mul_le_mul_right B both
    rw [Nat.add_mul] at bound
    rw [List.length_cons, Nat.succ_mul]
    omega

/-- After the final pattern P is fixed and a legal background chosen, the
    direct adaptive experiment is run with frozen summary values. The
    candidate pools must also avoid its directly observed raw entries. -/
def pool (X : Type) (legal target : Pred G) (cost : Cost G) (T B : Nat)
    (view : G → History → V) (qs : List (Ask G)) :=
  ∀ P, cost P (qs.length*T) → ∃ a, legal a ∧ P a ∧
    ∀ ys, ∃ (xs : List X) (put : X → G),
      0 < xs.length ∧ (∀ x ∈ xs, P (put x)) ∧ (∀ x ∈ xs, target (put x)) ∧
      (∀ x ∈ xs, view (put x) ys = view a ys) ∧
      (∀ q ∈ qs, rare legal P B xs put q)

theorem smallCount (xs : List X) (f : X → Bool) (lt : badCount xs f < xs.length) :
    ∃ x ∈ xs, f x ≠ true := by
  apply Classical.byContradiction
  intro no
  have each : ∀ x ∈ xs, f x = true := by
    intro x hx
    cases e : f x with
    | true => rfl
    | false => exact False.elim (no ⟨x, hx, by simp [e]⟩)
  rw [badCount, List.countP_eq_length_filter, List.filter_eq_self.mpr each] at lt
  exact Nat.lt_irrefl _ lt

/-- The same candidate preserves all addresses and the whole experiment. -/
theorem stable (legal target : Pred G) (cost : Cost G) (T B : Nat)
    (init : cost (fun _ => True) 0) (weaken : ∀ P n, cost P n → cost P (n+T))
    (view : G → History → V) (qs : List (Ask G)) (space : qs.length < B)
    (pay : ∀ q ∈ qs, payable legal cost T q)
    (fresh : pool X legal target cost T B view qs) :
    ∃ a b, legal a ∧ target b ∧ run b qs [] = run a qs [] ∧
      view b (run b qs []) = view a (run a qs []) := by
  obtain ⟨P, budget, _, frozen⟩ := lockAll T legal cost weaken qs pay [] _ 0 init
  rw [Nat.zero_add] at budget
  obtain ⟨a, hleg, ha, families⟩ := fresh P budget
  obtain ⟨xs, put, pos, keep, yes, probes, rareRows⟩ := families (run a qs [])
  have bound := replay legal P a hleg ha B xs put keep qs rareRows [] frozen
  have lim := Nat.mul_lt_mul_of_pos_right space pos
  rw [Nat.mul_comm B xs.length] at lim
  have lt := Nat.lt_of_mul_lt_mul_right (Nat.lt_of_le_of_lt bound lim)
  obtain ⟨x, hx, same⟩ := smallCount _ _ lt
  have eq : run (put x) qs [] = run a qs [] := by simpa using same
  exact ⟨a, put x, hleg, yes x hx, eq, by rw [eq]; exact probes x hx⟩

#print axioms lockAll
#print axioms replay
#print axioms stable
end ShortStability
