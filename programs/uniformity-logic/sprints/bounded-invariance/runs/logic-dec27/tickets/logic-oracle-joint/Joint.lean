import PinnedSpace
import PinnedCounts

/-!
A label in [0,F+B) is positive iff below F. Payloads lie in [0,R).
A hit fixes a payload AND forces a positive label. At the leaves,
allow abstentions and ignore missed probes for the upper bound.
-/
namespace SparseRows
open ExactCount

def positive (F : Nat) (x : Nat → Nat) : Nat → Bool :=
  fun i => decide (x i < F)

def options (F B : Nat) (hit : Option Nat) (v : Option Bool) : List Nat :=
  match hit, v with
  | some _, _ => List.range F
  | none, some true => List.range F
  | none, some false => List.range' F B
  | none, none => List.range (F+B)

def labels (F B : Nat) (h : View Nat) (v : Guess) : Nat → List (List Nat)
  | 0 => [[]]
  | n+1 => (cross (options F B (h n) (v n)) (labels F B h v n)).map
      (fun pair => pair.1 :: pair.2)

theorem optionsOk {F B x : Nat} {hit : Option Nat} {v : Option Bool}
    (bound : x < F+B) (memo : ∀ y, hit = some y → x < F)
    (correct : ∀ z, v = some z → decide (x < F) = z) :
    x ∈ options F B hit v := by
  cases hit with
  | some y => exact List.mem_range.mpr (memo y rfl)
  | none =>
    cases v with
    | none => exact List.mem_range.mpr bound
    | some z =>
      have ok := correct z rfl
      cases z with
      | true => exact List.mem_range.mpr (of_decide_eq_true ok)
      | false =>
        have := of_decide_eq_false ok
        exact List.mem_range'.mpr ⟨x-F, by omega, by omega⟩

theorem labelsOk {F B n : Nat} (h : View Nat) (v : Guess) (x y : Nat → Nat)
    (bound : ∀ i, i < n → x i < F+B)
    (memo : consistent n h (positive F x) y)
    (correct : agrees n v (positive F x)) :
    code x n ∈ labels F B h v n := by
  induction n with
  | zero => simp [code, labels]
  | succ n ih =>
    have thisRow := optionsOk (hit := h n) (v := v n) (bound n (by omega))
      (fun _ hv => of_decide_eq_true (memo n (by omega) _ hv).1)
      (correct n (by omega))
    have rest := ih (fun i hi => bound i (by omega))
      (fun i hi => memo i (by omega)) (fun i hi => correct i (by omega))
    rw [labels, code]
    exact List.mem_map.mpr ⟨_, pairIn thisRow rest, rfl⟩

def unitCost (F B : Nat) : Option Nat → Nat
  | some _ => F
  | none => B

def absent {α : Type} : Option α → Nat
  | none => 1
  | some _ => 0

theorem freeStep {α : Type} (v : View α) (n : Nat) :
    free v (n+1) = free v n + absent (v n) := by
  cases hv : v n <;> simp [free, absent, hv]

theorem freeLe {α : Type} (v : View α) (n : Nat) : free v n ≤ n := by
  induction n with
  | zero => exact Nat.le_refl 0
  | succ n ih => rw [freeStep]; cases v n <;> simp [absent] <;> omega

theorem optionBound {F B : Nat} (small : F ≤ B) (hit : Option Nat)
    (v : Option Bool) :
    (options F B hit v).length * B^absent v ≤
      unitCost F B hit * (F+B)^absent v := by
  cases hit <;> cases v with
  | none => simp [options, absent, unitCost, Nat.mul_comm, Nat.mul_add]
            <;> first | omega | exact Nat.mul_le_mul_left _ (by omega)
  | some b => cases b <;> simp [options, absent, unitCost, small]

def price (F B : Nat) (h : View Nat) (n : Nat) :=
  F^(n-free h n) * B^(free h n)

theorem priceStep (F B : Nat) (h : View Nat) (n : Nat) :
    price F B h (n+1) = unitCost F B (h n) * price F B h n := by
  have := freeLe h n
  unfold price
  rw [freeStep]
  cases h n with
  | none =>
    simp only [absent, unitCost, Nat.add_sub_add_right, Nat.pow_succ]
    ac_rfl
  | some y =>
    simp only [absent, unitCost, Nat.add_zero]
    rw [show n+1-free h n = n-free h n+1 by omega, Nat.pow_succ]
    ac_rfl

theorem labelBound {F B : Nat} (small : F ≤ B) (h : View Nat) (v : Guess)
    (n : Nat) :
    (labels F B h v n).length * B^(free v n) ≤
      price F B h n * (F+B)^(free v n) := by
  induction n with
  | zero => simp [labels, price, free]
  | succ n ih =>
    rw [labels, List.length_map, crossSize, priceStep, freeStep, Nat.pow_add, Nat.pow_add]
    have step := Nat.mul_le_mul (optionBound small (h n) (v n)) ih
    exact Nat.le_trans (Nat.le_of_eq (by ac_rfl) :
      _ ≤ (options F B (h n) (v n)).length * B^absent (v n) *
        ((labels F B h v n).length * B^free v n))
      (Nat.le_trans step (Nat.le_of_eq (by ac_rfl)))

theorem allowMore {F B z w a e : Nat} (cnt : z * B^a ≤ w * (F+B)^a)
    (few : a ≤ e) : z * B^e ≤ w * (F+B)^e := by
  have step := Nat.mul_le_mul cnt
    (Nat.pow_le_pow_left (show B ≤ F+B by omega) (e-a))
  simpa only [Nat.mul_assoc, ← Nat.pow_add, Nat.add_sub_of_le few] using step

def weight (F B R e n : Nat) (h : View Nat) :=
  price F B h n * (F+B)^e * R^free h n

theorem hitWeight {n i : Nat} (F B R e y : Nat) (h : View Nat)
    (inside : i < n) (fresh : h i = none) :
    weight F B R e n (remember h i y) * (B*R) =
      weight F B R e n h * F := by
  have drop := freeDrop h i y n fresh
  rw [if_pos inside] at drop
  have := freeLe h n
  have diff : n-free (remember h i y) n = n-free h n+1 := by omega
  unfold weight price
  rw [diff, Nat.pow_succ, ← drop, Nat.pow_succ B, Nat.pow_succ R]
  ac_rfl

def coveredData {n q : Nat} (F B R e : Nat) (h : View Nat) :
    Tree n q → List (List Nat × List Nat)
  | .out v =>
    if free v n ≤ e then cross (labels F B h v n) (extensions (List.range R) h n)
    else []
  | .ask i y yes no =>
    match h i with
    | some z => if z = y then coveredData F B R e h yes else coveredData F B R e h no
    | none => coveredData F B R e (remember h i y) yes ++ coveredData F B R e h no

theorem contains {n q F B R e : Nat} (x y : Nat → Nat)
    (bx : ∀ i, i < n → x i < F+B) (byy : ∀ i, i < n → y i < R)
    (h : View Nat) (t : Tree n q) (memo : consistent n h (positive F x) y)
    (ok : agrees n (run (positive F x) y t) (positive F x))
    (few : free (run (positive F x) y t) n ≤ e) :
    (code x n, code y n) ∈ coveredData F B R e h t := by
  induction t generalizing h with
  | out v =>
    simp only [run] at ok few
    rw [coveredData, if_pos few]
    exact pairIn (labelsOk h v x y bx memo ok)
      (extend _ _ _ _ (fun i hi => List.mem_range.mpr (byy i hi))
        (fun i hi z hz => (memo i hi z hz).2))
  | ask i p yes no hy hn =>
    simp only [run] at ok few
    rw [coveredData]
    cases old : h i with
    | some z =>
      have known := memo i i.isLt z old
      by_cases eq : z = p
      · rw [if_pos ⟨known.1, known.2.trans eq⟩] at ok few
        simp only [if_pos eq]
        exact hy h memo ok few
      · have miss : ¬(positive F x i = true ∧ y i = p) :=
          fun hit => eq (known.2.symm.trans hit.2)
        rw [if_neg miss] at ok few
        simp only [if_neg eq]
        exact hn h memo ok few
    | none =>
      by_cases hit : positive F x i = true ∧ y i = p
      · rw [if_pos hit] at ok few
        apply List.mem_append_left
        apply hy _ _ ok few
        intro j hj z hz
        by_cases same : j = i.val
        · subst j
          simp [remember] at hz
          exact ⟨hit.1, hit.2.trans hz⟩
        · simp [remember, same] at hz
          exact memo j hj z hz
      · rw [if_neg hit] at ok few
        exact List.mem_append_right _ (hn h memo ok few)

theorem padStep {z w A F q : Nat} (ih : z * A^q ≤ w * (A+F)^q) :
    z * A^(q+1) ≤ w * (A+F)^(q+1) := by
  rw [Nat.pow_succ, Nat.pow_succ, ← Nat.mul_assoc, ← Nat.mul_assoc]
  exact Nat.mul_le_mul ih (by omega)

theorem bounded {n q F B : Nat} (small : F ≤ B) (R e : Nat)
    (h : View Nat) (t : Tree n q) :
    (coveredData F B R e h t).length * B^e * (B*R)^q ≤
      weight F B R e n h * (B*R+F)^q := by
  induction t generalizing h with
  | out v =>
    rw [coveredData]
    split
    · rename_i few
      rw [crossSize, extensionSize, List.length_range, Nat.mul_right_comm _ (R^free h n) (B^e)]
      exact Nat.mul_le_mul
        (Nat.mul_le_mul_right _ (allowMore (labelBound small h v n) few))
        (Nat.pow_le_pow_left (Nat.le_add_right _ _) _)
    · simp
  | @ask j i y yes no hy hn =>
    rw [coveredData]
    cases old : h i with
    | some z =>
      by_cases eq : z = y
      · simp only [if_pos eq]
        exact padStep (hy h)
      · simp only [if_neg eq]
        exact padStep (hn h)
    | none =>
      let h' := remember h i y
      let a := (coveredData F B R e h' yes).length
      let b := (coveredData F B R e h no).length
      let w := weight F B R e n
      let C := (B*R+F)^j
      have paid : w h' * C * (B*R) = w h * C * F := by
        rw [Nat.mul_right_comm, show w h' * (B*R) = w h * F from
          hitWeight F B R e y h i.isLt old]
        ac_rfl
      rw [List.length_append]
      calc
        (a+b)*B^e*(B*R)^(j+1) =
            a*B^e*(B*R)^j*(B*R) + b*B^e*(B*R)^j*(B*R) := by
              rw [Nat.pow_succ, ← Nat.mul_assoc, Nat.add_mul, Nat.add_mul, Nat.add_mul]
        _ ≤ w h'*C*(B*R) + w h*C*(B*R) :=
          Nat.add_le_add (Nat.mul_le_mul_right _ (hy h')) (Nat.mul_le_mul_right _ (hn h))
        _ = w h*C*(B*R+F) := by rw [paid, Nat.mul_add, Nat.add_comm]
        _ = _ := by rw [Nat.pow_succ, ← Nat.mul_assoc]

abbrev Block := List Nat × List Nat

theorem distinct (xs ys : List Block) (one : xs.Nodup)
    (subset : ∀ x ∈ xs, x ∈ ys) : xs.length ≤ ys.length := by
  induction xs generalizing ys with
  | nil => simp
  | cons z xs ih =>
    obtain ⟨missing, rest⟩ := List.nodup_cons.mp one
    have here := subset z (by simp)
    have bound := ih (ys.erase z) rest (by
      intro y hy
      have ne : y ≠ z := fun eq => missing (eq ▸ hy)
      exact (List.mem_erase_of_ne ne).mpr (subset y (List.mem_cons.mpr (.inr hy))))
    rw [List.length_erase_of_mem here] at bound
    have pos : 0 < ys.length := by cases ys <;> simp_all
    rw [List.length_cons]
    omega

theorem allTrees {n q F B : Nat} (small : F ≤ B) (R e : Nat)
    (ts : List (Tree n q)) :
    (ts.flatMap (coveredData F B R e blank)).length * B^e * (B*R)^q ≤
      ts.length * (B^n * (F+B)^e * R^n * (B*R+F)^q) := by
  induction ts with
  | nil => simp
  | cons t ts ih =>
    have head := bounded small R e blank t
    simp only [weight, price, freeBlank, Nat.sub_self, Nat.pow_zero, Nat.one_mul] at head
    rw [List.flatMap_cons, List.length_append, Nat.add_mul, Nat.add_mul, List.length_cons,
      Nat.succ_mul, Nat.add_comm]
    exact Nat.add_le_add ih head

/-- A stream chooses one of at most 2^s trees. The sample space has
((F+B)*R)^n distinct labelled blocks, and e omissions are permitted.
This is the biased first-hit bound with the denominators cleared. -/
theorem weighted {n q s F B : Nat} (small : F ≤ B) (R e : Nat)
    (ts : List (Tree n q)) (limit : ts.length ≤ 2^s)
    (xs : List Block) (one : xs.Nodup)
    (success : ∀ z ∈ xs, ∃ (x y : Nat → Nat), z = (code x n, code y n) ∧
      (∀ i, i < n → x i < F+B) ∧ (∀ i, i < n → y i < R) ∧
      ∃ t ∈ ts, agrees n (run (positive F x) y t) (positive F x) ∧
        free (run (positive F x) y t) n ≤ e) :
    xs.length * B^e * (B*R)^q ≤ 2^s * (B^n * (F+B)^e * R^n * (B*R+F)^q) := by
  have inc : xs.length ≤ (ts.flatMap (coveredData F B R e blank)).length := by
    apply distinct _ _ one
    intro z hz
    obtain ⟨x,y,rfl,bx,byy,t,ht,ok,few⟩ := success z hz
    refine List.mem_flatMap.mpr ⟨t,ht,contains x y bx byy blank t ?_ ok few⟩
    simp [consistent,blank]
  exact Nat.le_trans (Nat.mul_le_mul_right _ (Nat.mul_le_mul_right _ inc))
    (Nat.le_trans (allTrees small R e ts) (Nat.mul_le_mul_right _ limit))

#print axioms weighted
end SparseRows

/-!
Freeze the entire separate row table here. Its direct answers are constants
in the trials and its summary dependencies are included in the fixed rules.
Raw sites in this section are precisely the column probes.
-/
namespace SingleMark
open SpaceDiagonal

abbrev Candidates := Nat → Nat → Nat
variable (r : Rules) (h : Inspectors) (width : Nat → Nat) (z : Candidates)

def first (x : Raw) (m i : Nat) :=
  (List.range m).all (fun j => decide (x j i = none))

def activate (x : Raw) (m i : Nat) : Option Nat :=
  if i < width m ∧ first x m i = true ∧ (tested r h x m i).1 = true then
    some (z m i)
  else none

def table (m : Nat) : Row :=
  activate r h width z
    (fun j => if _prior : j < m then table j else fun _ => none) m
termination_by m

local notation "X" => table r h width z

theorem stage (m : Nat) : X m = activate r h width z (before X m) m := by
  rw [table]
  congr 2

/-- Changing all candidate payloads from stage m onward leaves all
probe transcripts through stage m unchanged. -/
theorem prior (w : Candidates) (m : Nat)
    (same : ∀ a, a < m → z a = w a) :
    before X m = before (table r h width w) m := by
  induction m using Nat.strongRecOn with
  | ind m ih =>
    funext a
    by_cases early : a < m
    · simp only [before, if_pos early]
      rw [stage, stage r h width w]
      have eq := ih a early (fun j hj => same j (by omega))
      rw [eq]
      funext i
      simp only [activate, same a early]
    · simp [before,early]

theorem independent (w : Candidates) (m : Nat)
    (same : ∀ a, a < m → z a = w a) (j i : Nat) (le : j ≤ m) :
    tested r h X j i = tested r h (table r h width w) j i := by
  have eq := congrArg (fun x => before x j) (prior r h width z w m same)
  simp only [earlier _ le] at eq
  simp only [tested, eq]

theorem placed (m i a : Nat) (put : X m i = some a) :
    i < width m ∧ a = z m i ∧ (∀ j, j < m → X j i = none) ∧
    (tested r h X m i).1 = true := by
  rw [stage, activate] at put
  split at put
  · rename_i test
    refine ⟨test.1, (Option.some.inj put).symm, ?_, ?_⟩
    · intro j hj
      have got := List.all_eq_true.mp test.2.1 j (List.mem_range.mpr hj)
      simpa [before, hj] using got
    · simpa only [tested, earlier _ (Nat.le_refl m)] using test.2.2
  · contradiction

theorem unique (m t i : Nat) (one : X m i ≠ none) (two : X t i ≠ none) : m = t := by
  obtain ⟨a,ha⟩ := Option.ne_none_iff_exists.mp one
  obtain ⟨b,hb⟩ := Option.ne_none_iff_exists.mp two
  have no1 := (placed r h width z m i a ha.symm).2.2.1
  have no2 := (placed r h width z t i b hb.symm).2.2.1
  by_cases lt : t < m
  · exact False.elim (two (no1 t lt))
  by_cases gt : m < t
  · exact False.elim (one (no2 m gt))
  omega

/-- One natural number in [0,T+1] represents all visible entries of
a column given the candidate array. Zero means absent. -/
theorem field (i T : Nat) :
    ∃ v ≤ T+1, ∀ m ≤ T, X m i = if v = m+1 then some (z m i) else none := by
  by_cases hit : ∃ m ≤ T, X m i ≠ none
  · obtain ⟨t,le,atT⟩ := hit
    refine ⟨t+1,by omega,?_⟩
    intro m _
    by_cases eq : t = m
    · subst t
      obtain ⟨a, ha⟩ := Option.ne_none_iff_exists.mp atT
      rw [if_pos rfl, ← (placed r h width z m i a ha.symm).2.1]
      exact ha.symm
    · rw [if_neg (by omega : t+1 ≠ m+1)]
      exact Classical.byContradiction fun other => eq (unique r h width z t m i atT other)
  · refine ⟨0,by omega,?_⟩
    intro m le
    rw [if_neg (by omega : 0 ≠ m+1)]
    exact Classical.byContradiction fun hm => hit ⟨m,le,hm⟩

def safe : Prop :=
  ∀ m i t j, i < width m → m ≤ t → j < width t →
    (t,j,z t j) ∉ (tested r h X m i).2

theorem replay (fresh : safe r h width z) (m i : Nat) (act : i < width m) :
    (tested r h X m i).1 = (trace (h m i) r X).1 := by
  apply preserve
  · exact earlier _ (Nat.le_refl m)
  · rintro ⟨t,j,a⟩ mem
    by_cases old : t < m
    · simp [atSite,before,old]
    · have ne : X t j ≠ some a := by
        intro put
        obtain ⟨live, rfl, _⟩ := placed r h width z t j a put
        exact fresh m i t j act (by omega) live mem
      simp [atSite,before,old,ne]

theorem eventual (fresh : safe r h width z) (i : Nat)
    (sound : ∀ m, i < width m → (trace (h m i) r X).1 = true → ¬ accepts X i (m+1)) :
    (∀ n, ¬ accepts X i n) ∧
      ∀ m, i < width m → (trace (h m i) r X).1 = false := by
  have empty : ∀ m, X m i = none := by
    intro m
    cases put : X m i with
    | none => rfl
    | some a =>
      obtain ⟨act, _, _, neg⟩ := placed r h width z m i a put
      rw [replay r h width z fresh m i act] at neg
      exact False.elim (sound m act neg ⟨m, Nat.le_refl _, by simp [put]⟩)
  constructor
  · rintro n ⟨m, _, pos⟩
    exact pos (empty m)
  · intro m act
    rw [← replay r h width z fresh m i act]
    have no := empty m
    have past : first (before X m) m i = true := by
      apply List.all_eq_true.mpr
      intro t ht
      simp [before, List.mem_range.mp ht, empty]
    rw [stage, activate] at no
    cases neg : (tested r h X m i).1 with
    | false => rfl
    | true =>
      have neg' : (tested r h (before X m) m i).1 = true := by
        simpa only [tested, earlier _ (Nat.le_refl m)] using neg
      rw [if_pos ⟨act,past,neg'⟩] at no
      contradiction

#print axioms independent
#print axioms field
#print axioms replay
#print axioms eventual
end SingleMark
