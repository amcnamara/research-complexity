import Std.Tactic

/-!
Counting adaptive guesses on N rows. Row i has a Boolean value and one
payload in [0,R), queried by asking if the value is true AND the payload
equals the proposed integer. A leaf can abstain on at most e rows.
The cover can have duplicates. Every successful assignment is contained
in it, so an upper bound on its length is an upper bound on the count.
-/
namespace ExactCount

def cross {α β : Type} (xs : List α) (ys : List β) :=
  xs.flatMap fun x => ys.map fun y => (x,y)

theorem crossSize {α β : Type} (xs : List α) (ys : List β) :
    (cross xs ys).length = xs.length * ys.length := by
  induction xs with
  | nil => simp [cross]
  | cons x xs ih =>
    unfold cross at *
    simp [ih, Nat.succ_mul, Nat.add_comm]

theorem pairIn {α β : Type} {xs : List α} {ys : List β} {x : α} {y : β}
    (hx : x ∈ xs) (hy : y ∈ ys) : (x,y) ∈ cross xs ys :=
  List.mem_flatMap.mpr ⟨x, hx, List.mem_map.mpr ⟨y, hy, rfl⟩⟩

abbrev View (α : Type) := Nat → Option α

def free {α : Type} (v : View α) : Nat → Nat
  | 0 => 0
  | n+1 => match v n with
    | none => free v n + 1
    | some _ => free v n

def values {α : Type} (xs : List α) : Option α → List α
  | none => xs
  | some x => [x]

def extensions {α : Type} (xs : List α) (v : View α) : Nat → List (List α)
  | 0 => [[]]
  | n+1 => (cross (values xs (v n)) (extensions xs v n)).map
      (fun pair => pair.1 :: pair.2)

def code {α : Type} (f : Nat → α) : Nat → List α
  | 0 => []
  | n+1 => f n :: code f n

theorem extensionSize {α : Type} (xs : List α) (v : View α) (n : Nat) :
    (extensions xs v n).length = xs.length ^ free v n := by
  induction n with
  | zero => simp [extensions, free]
  | succ n ih =>
    rw [extensions, List.length_map, crossSize, ih]
    cases h : v n <;> simp [free, h, values, Nat.pow_succ, Nat.mul_comm]

def agrees {α : Type} (n : Nat) (v : View α) (f : Nat → α) :=
  ∀ i, i < n → ∀ x, v i = some x → f i = x

theorem extend {α : Type} (xs : List α) (v : View α) (n : Nat) (f : Nat → α)
    (mem : ∀ i, i < n → f i ∈ xs) (ok : agrees n v f) :
    code f n ∈ extensions xs v n := by
  induction n with
  | zero => simp [extensions, code]
  | succ n ih =>
    have one : f n ∈ values xs (v n) := by
      cases h : v n with
      | none => exact mem n (by omega)
      | some x => simp [values, ok n (by omega) x h]
    have rest := ih (fun i h => mem i (by omega))
      (fun i h => ok i (by omega))
    rw [extensions, code]
    exact List.mem_map.mpr ⟨_, pairIn one rest, rfl⟩

def remember (h : View Nat) (i y : Nat) : View Nat :=
  fun j => if j = i then some y else h j

theorem freeDrop (h : View Nat) (i y n : Nat) (fresh : h i = none) :
    free (remember h i y) n + (if i < n then 1 else 0) = free h n := by
  induction n with
  | zero => simp [free]
  | succ n ih =>
    rw [free, free, remember]
    by_cases same : n = i
    · subst n
      simpa [fresh, remember] using congrArg Nat.succ ih
    · have eq : (i < n+1) = (i < n) := propext (by omega)
      cases hn : h n <;> simp [remember, same, eq, hn] at * <;> omega

abbrev Guess := View Bool
abbrev Data := List Bool × List Nat

inductive Tree (n : Nat) : Nat → Type where
  | out {q : Nat} (v : Guess) : Tree n q
  | ask {q : Nat} (i : Fin n) (y : Nat) (yes no : Tree n q) : Tree n (q+1)

def run {n q : Nat} (b : Nat → Bool) (p : Nat → Nat) : Tree n q → Guess
  | .out v => v
  | .ask i y yes no =>
    if b i = true ∧ p i = y then run b p yes else run b p no

/-- Keep only first hits. Before a hit, a miss imposes no extra constraint
on the list of candidates. After a hit the whole row is known. -/
def cover {n q : Nat} (R e : Nat) (h : View Nat) : Tree n q → List Data
  | .out v =>
    if free v n ≤ e then
      cross (extensions [true,false] v n) (extensions (List.range R) h n)
    else []
  | .ask i y yes no =>
    match h i with
    | some z => if z = y then cover R e h yes else cover R e h no
    | none => cover R e (remember h i y) yes ++ cover R e h no

def consistent (n : Nat) (h : View Nat) (b : Nat → Bool) (p : Nat → Nat) :=
  ∀ i, i < n → ∀ y, h i = some y → b i = true ∧ p i = y

theorem covered {n q : Nat} (R e : Nat) (b : Nat → Bool) (p : Nat → Nat)
    (range : ∀ i, i < n → p i < R) (h : View Nat) (t : Tree n q)
    (memo : consistent n h b p) (truth : agrees n (run b p t) b)
    (many : free (run b p t) n ≤ e) :
    (code b n, code p n) ∈ cover R e h t := by
  induction t generalizing h with
  | out v =>
    simp only [run] at truth many
    rw [cover, if_pos many]
    apply pairIn
    · exact extend _ _ _ _ (fun i _ => by cases b i <;> simp) truth
    · exact extend _ _ _ _ (fun i hi => List.mem_range.mpr (range i hi))
        (fun i hi y hy => (memo i hi y hy).2)
  | ask i y yes no ih₁ ih₂ =>
    simp only [run] at truth many
    rw [cover]
    cases old : h i with
    | some z =>
      have fact := memo i i.isLt z old
      by_cases eq : z = y
      · rw [if_pos ⟨fact.1, fact.2.trans eq⟩] at truth many
        simp only [if_pos eq]
        exact ih₁ h memo truth many
      · have miss : ¬(b i = true ∧ p i = y) :=
          fun hit => eq (fact.2.symm.trans hit.2)
        rw [if_neg miss] at truth many
        simp only [if_neg eq]
        exact ih₂ h memo truth many
    | none =>
      by_cases hit : b i = true ∧ p i = y
      · rw [if_pos hit] at truth many
        apply List.mem_append_left
        apply ih₁ _ _ truth many
        intro j hj z hz
        by_cases same : j = i.val
        · subst j
          simp [remember] at hz
          exact ⟨hit.1, hit.2.trans hz⟩
        · simp [remember, same] at hz
          exact memo j hj z hz
      · rw [if_neg hit] at truth many
        exact List.mem_append_right _ (ih₂ h memo truth many)

theorem addStep {u R q z : Nat} (ih : u * R^q ≤ z * (R+1)^q) :
    u * R^(q+1) ≤ z * (R+1)^(q+1) := by
  rw [Nat.pow_succ, Nat.pow_succ, ← Nat.mul_assoc, ← Nat.mul_assoc]
  exact Nat.mul_le_mul ih (Nat.le_succ R)

theorem coverSize {n q : Nat} (R e : Nat) (h : View Nat) (t : Tree n q) :
    (cover R e h t).length * R^q ≤ (2^e * R^free h n) * (R+1)^q := by
  induction t generalizing h with
  | out v =>
    rw [cover]
    split
    · rename_i many
      rw [crossSize, extensionSize, extensionSize, List.length_range]
      exact Nat.mul_le_mul
        (Nat.mul_le_mul_right _ (Nat.pow_le_pow_right (by decide : 2 > 0) many))
        (Nat.pow_le_pow_left (Nat.le_succ R) _)
    · simp
  | @ask j i y yes no ih₁ ih₂ =>
    rw [cover]
    cases old : h i with
    | some z =>
      by_cases eq : z = y
      · simp only [if_pos eq]
        exact addStep (ih₁ h)
      · simp only [if_neg eq]
        exact addStep (ih₂ h)
    | none =>
      have drop := freeDrop h i y n old
      rw [if_pos i.isLt] at drop
      let h' := remember h i y
      let weight := fun (s : View Nat) => (2^e * R^free s n) * (R+1)^j
      have eq : weight h' * R = weight h := by
        unfold weight h'
        rw [← drop, Nat.pow_succ]
        ac_rfl
      let a := (cover R e h' yes).length
      let b := (cover R e h no).length
      rw [List.length_append]
      calc
        (a+b) * R^(j+1) = a*R^j*R + b*R^j*R := by
          rw [Nat.pow_succ, ← Nat.mul_assoc, Nat.add_mul, Nat.add_mul]
        _ ≤ weight h' * R + weight h * R :=
          Nat.add_le_add (Nat.mul_le_mul_right R (ih₁ h'))
            (Nat.mul_le_mul_right R (ih₂ h))
        _ = weight h * (R+1) := by rw [eq, Nat.mul_succ, Nat.add_comm]
        _ = _ := by rw [Nat.pow_succ, ← Nat.mul_assoc]

def blank : View Nat := fun _ => none

theorem freeBlank (n : Nat) : free blank n = n := by
  induction n with
  | zero => rfl
  | succ n ih => simp [free, blank] at *; exact ih

def batch {n q : Nat} (R e : Nat) (ts : List (Tree n q)) : List Data :=
  ts.flatMap (cover R e blank)

theorem batchSize {n q : Nat} (R e : Nat) (ts : List (Tree n q)) :
    (batch R e ts).length * R^q ≤ ts.length * (2^e * R^n * (R+1)^q) := by
  induction ts with
  | nil => simp [batch]
  | cons t ts ih =>
    have head := coverSize R e blank t
    rw [freeBlank] at head
    unfold batch at *
    rw [List.flatMap_cons, List.length_append, Nat.add_mul, List.length_cons,
      Nat.succ_mul, Nat.add_comm]
    exact Nat.add_le_add ih head

/-- Each tree is a possible fixed stream. Every assignment with at most
e abstentions and no error on at least one tree is in this common cover. -/
theorem counting {n q s : Nat} (R e : Nat) (ts : List (Tree n q))
    (limit : ts.length ≤ 2^s) :
    (batch R e ts).length * R^q ≤ 2^s * (2^e * R^n * (R+1)^q) ∧
    ∀ (b : Nat → Bool) (p : Nat → Nat), (∀ i, i < n → p i < R) →
      (∃ t ∈ ts, agrees n (run b p t) b ∧ free (run b p t) n ≤ e) →
        (code b n, code p n) ∈ batch R e ts := by
  constructor
  · exact Nat.le_trans (batchSize R e ts) (Nat.mul_le_mul_right _ limit)
  · rintro b p range ⟨t, ht, truth, many⟩
    apply List.mem_flatMap.mpr
    refine ⟨t, ht, covered R e b p range blank t ?_ truth many⟩
    simp [consistent, blank]

#print axioms counting
end ExactCount

namespace ExactCount

theorem distinctSize (xs ys : List Data) (one : xs.Nodup)
    (inc : ∀ x ∈ xs, x ∈ ys) : xs.length ≤ ys.length := by
  induction xs generalizing ys with
  | nil => simp
  | cons x xs ih =>
    obtain ⟨notin, rest⟩ := List.nodup_cons.mp one
    have hx := inc x (by simp)
    have bound := ih (ys.erase x) rest (by
      intro y hy
      have ne : y ≠ x := fun eq => notin (eq ▸ hy)
      exact (List.mem_erase_of_ne ne).mpr (inc y (List.mem_cons.mpr (.inr hy))))
    rw [List.length_erase_of_mem hx] at bound
    have pos : 0 < ys.length := by cases ys <;> simp_all
    rw [List.length_cons]
    omega

/-- The probability bound after clearing denominators. The sample space
has (2R)^n elements and e is the permitted number of missing answers. -/
theorem successes {n q s : Nat} (R e : Nat) (ts : List (Tree n q))
    (limit : ts.length ≤ 2^s) (xs : List Data) (one : xs.Nodup)
    (ok : ∀ x ∈ xs, ∃ (b : Nat → Bool) (p : Nat → Nat),
      x = (code b n, code p n) ∧ (∀ i, i < n → p i < R) ∧
      ∃ t ∈ ts, agrees n (run b p t) b ∧ free (run b p t) n ≤ e) :
    xs.length * R^q ≤ 2^s * (2^e * R^n * (R+1)^q) := by
  obtain ⟨size, mem⟩ := counting R e ts limit
  refine Nat.le_trans (Nat.mul_le_mul_right _ (distinctSize _ _ one ?_)) size
  intro x hx
  obtain ⟨b, p, rfl, range, hit⟩ := ok x hx
  exact mem b p range hit

theorem bernoulli (R j : Nat) (hj : j ≤ R) :
    (R-j) * (R+1)^j ≤ R * R^j := by
  induction j with
  | zero => simp
  | succ j ih =>
    have step : (R-(j+1)) * (R+1) ≤ (R-j) * R := by
      have eq : R-j = (R-(j+1)) + 1 := by omega
      rw [eq, Nat.add_mul, Nat.one_mul, Nat.mul_succ]
      exact Nat.add_le_add_left (Nat.sub_le R _) _
    rw [Nat.pow_succ, Nat.pow_succ]
    calc
      _ = (R-(j+1)) * (R+1) * (R+1)^j := by ac_rfl
      _ ≤ (R-j) * R * (R+1)^j := Nat.mul_le_mul_right _ step
      _ = (R-j) * (R+1)^j * R := by ac_rfl
      _ ≤ _ := by rw [← Nat.mul_assoc R (R^j) R]; exact Nat.mul_le_mul_right R (ih (by omega))

theorem inflation (R u : Nat) (even : R = u+u) (pos : 0 < R) :
    (R+1)^R ≤ 4 * R^R := by
  have aux := bernoulli R u (by omega)
  rw [show R-u = u by omega, show R * R^u = u * (2 * R^u) by
    rw [← Nat.mul_assoc, Nat.mul_two, ← even]] at aux
  have half := Nat.le_of_mul_le_mul_left aux (by omega)
  rw [even, Nat.pow_add, Nat.pow_add]
  rw [even] at half
  exact Nat.le_trans (Nat.mul_le_mul half half) (by
    rw [show (4 : Nat) = 2 * 2 by decide]
    exact Nat.le_of_eq (by ac_rfl))

#print axioms successes
#print axioms inflation
end ExactCount

namespace ExactClock

def ones (v : Nat) : Nat :=
  if v = 0 then 0 else ones (v/2) + v%2
termination_by v
decreasing_by omega

/-- Trailing zeros on a positive value. The underflow at zero is separate. -/
def trailing (v : Nat) : Nat :=
  if v = 0 ∨ v%2 = 1 then 0 else trailing (v/2) + 1
termination_by v
decreasing_by omega

theorem carry (v : Nat) :
    ones (v+1) + trailing (v+1) = ones v + 1 := by
  induction v using Nat.strongRecOn with
  | ind v ih =>
    rw [ones.eq_def (v+1), trailing.eq_def (v+1), if_neg (Nat.succ_ne_zero _)]
    by_cases h : v%2 = 0
    · rw [if_pos (Or.inr (by omega : (v+1)%2 = 1))]
      rw [show (v+1)/2 = v/2 by omega, show (v+1)%2 = 1 by omega]
      have eq : ones v = ones (v/2) := by
        by_cases z : v = 0
        · subst v; rfl
        · rw [ones.eq_def v, if_neg z, h, Nat.add_zero]
      rw [← eq, Nat.add_zero]
    · rw [if_neg (by omega : ¬((v+1) = 0 ∨ (v+1)%2 = 1))]
      rw [show (v+1)/2 = v/2+1 by omega, show (v+1)%2 = 0 by omega]
      rw [ones.eq_def v, if_neg (by omega : v ≠ 0)]
      have prev := ih (v/2) (by omega)
      omega

def delay : Nat → Nat
  | 0 => 0
  | v+1 => delay v + (2 * trailing (v+1) + 2)

theorem compensated (u : Nat) : delay u + 2 * ones u = 4*u := by
  induction u with
  | zero => rw [delay, ones.eq_def 0]; simp
  | succ u ih =>
    rw [delay]
    have step := carry u
    omega

theorem clock (k L u r : Nat) :
    (2*k+3) + (k+2)^10 + (L+2) + (2*ones u+r+1) + delay u + (k+1) =
      ((k+2)^10 + L + 3*k + 7) + 4*u + r := by
  have := compensated u
  omega

theorem increasing (h u v : Nat) (hlt : u < v) :
    delay u + (h+1) < delay v + (h+1) := by
  induction v with
  | zero => omega
  | succ v ih =>
    rw [delay]
    by_cases hh : u = v
    · subst v; omega
    · have := ih (by omega); omega

#print axioms clock
#print axioms increasing
end ExactClock

namespace ExactClock

theorem spacedClock (k L j u r : Nat) :
    (2*k+3) + (k+2)^10 + (L+2) + (2*ones u+r+1) + delay u + (j+1) =
      ((k+2)^10 + L + 2*k + j + 7) + 4*u + r := by
  have := compensated u
  omega

theorem withinBlock {x k j : Nat} (fit : x < 2^k) (wide : k < j) :
    2^k + x < 2^j := by
  have bound := Nat.pow_le_pow_right (by decide : 2 > 0)
    (show k+1 ≤ j by omega)
  rw [Nat.pow_succ] at bound
  omega

theorem splitPower {x y k j : Nat} (hx : x < 2^k) (hy : y < 2^j)
    (eq : 2^k+x = 2^j+y) : k = j ∧ x = y := by
  have same : k = j := by
    by_cases lt : k < j
    · have := withinBlock hx lt; omega
    by_cases gt : j < k
    · have := withinBlock hy gt; omega
    omega
  subst j
  omega

/-- Different rows have different padded times, even for nonmonotone widths. -/
theorem uniqueRow {x y k l j m : Nat} (hx : x < 2^k) (hy : y < 2^l)
    (wide : k < j) (wider : l < m) (eq : 2^j + (2^k+x) = 2^m + (2^l+y)) :
    k = l ∧ x = y :=
  splitPower hx hy (splitPower (withinBlock hx wide) (withinBlock hy wider) eq).2

#print axioms spacedClock
#print axioms uniqueRow
end ExactClock
