import Jump

/-! Transfer physical gates to graded diagonal executions on exactly
the same vertex type. Do not pad any jump with extra vertices. -/

namespace Slack.Jump
open FullRead Finset
open scoped Classical
noncomputable section
variable {n : ℕ} {V : Type} (M : Jump n V)

def sample (v : V) : Input n × ℕ :=
  if h : ∃ p : Input n × ℕ, p.2 ≤ len n ∧ M.run p.1 p.2 = v then Classical.choose h
  else (fun _ => false, 0)

def probe (v : V) : Option (Addr n) :=
  match M.wire v with
  | .inl _ => none
  | .inr j => some j

def path (x : Table n) (i : Addr n) (t : ℕ) :=
  if t ≤ len n then M.run (diag i x) t else M.run (fun _ => false) (len n)

theorem path_eq (x : Table n) (i : Addr n) {t : ℕ} (h : t ≤ len n) :
    M.path x i t = M.run (diag i x) t := if_pos h

theorem data_iff (v : V) (j : Addr n) :
    M.probe v = some j ↔ M.wire v = .inr j := by
  unfold probe
  cases M.wire v <;> simp

variable {M} (C : M.Complete)
namespace Complete

def read (v : V) :=
  univ.filter (fun j : Addr n => C.pos (M.sample v).1 (.inr j) < (M.sample v).2)

include C in
theorem sample_run (z : Input n) (t : ℕ) (ht : t ≤ len n) :
    (M.sample (M.run z t)).2 = t ∧
    ∀ a, C.pos (M.sample (M.run z t)).1 a < (M.sample (M.run z t)).2 ↔ C.pos z a < t := by
  have h : ∃ p : Input n × ℕ, p.2 ≤ len n ∧ M.run p.1 p.2 = M.run z t := ⟨(z,t), ht, rfl⟩
  rw [sample, dif_pos h]
  exact C.merge (Classical.choose_spec h).1 ht (Classical.choose_spec h).2

theorem seen (x : Table n) (i : Addr n) (t : ℕ) (j : Addr n) :
    j ∈ C.read (M.path x i t) ↔ C.pos (diag i x) (.inr j) < t := by
  rw [read, mem_filter, and_iff_right (mem_univ _)]
  by_cases h : t ≤ len n
  · rw [M.path_eq _ _ h]
    exact (C.sample_run _ _ h).2 _
  rw [path, if_neg h, (C.sample_run _ _ le_rfl).2]
  exact iff_of_true (C.all _ _) ((C.all _ _).trans (by omega))

include C in
theorem address_budget (x : Table n) (i : Addr n) :
    ((range (len n)).filter (fun t => M.probe (M.path x i t) = none)).card ≤ 2*n := by
  let z := diag i x
  let A := (range (len n)).filter (fun t => M.probe (M.path x i t) = none)
  have sub : A ⊆ univ.image (fun a : Bool × Fin n => C.pos z (.inl a)) := by
    intro t ht
    obtain ⟨hs, hm⟩ := mem_filter.mp ht
    have hu := mem_range.mp hs
    rw [M.path_eq x i hu.le] at hm
    cases h : M.wire (M.run z t) with
    | inl a => exact mem_image.mpr ⟨a, mem_univ _, (C.order z t hu _).mp h⟩
    | inr j =>
      have eq := (M.data_iff _ j).mpr h
      change M.probe (M.run z t) = none at hm
      rw [hm] at eq
      contradiction
  exact (card_le_card sub).trans (card_image_le.trans (by simp))

def program : Program n (len n) (Addr n) V where
  start := M.root
  stop := M.run (fun _ => false) (len n)
  rank := fun v => (M.sample v).2
  read := C.read
  wire := M.probe
  addrStep := fun v i => M.go v (diag i (fun _ => false) (M.wire v))
  dataStep := M.go
  output := M.out
  path := M.path
  pos := fun x i j => C.pos (diag i x) (.inr j)
  initial := fun x i => by rw [M.path_eq _ _ (Nat.zero_le _), run]
  final := fun _ _ _ h => if_neg (not_le.mpr h)
  ranked := by
    intro x i t ht
    rw [M.path_eq _ _ ht]
    exact (C.sample_run _ _ ht).1
  step := by
    intro x i t ht
    rw [M.path_eq _ _ ht.le, M.path_eq _ _ ht, run]
    unfold probe
    cases M.wire (M.run (diag i x) t) <;> rfl
  once := fun _ _ _ => C.all _ _
  lookup := by
    intro x i t j ht
    rw [M.path_eq _ _ ht.le, M.data_iff]
    exact C.order (diag i x) t ht _
  seen := C.seen
  addrCount := C.address_budget

theorem result (x : Table n) (i : Addr n) :
    C.program.answer x i = M.output (diag i x) := by
  change M.out (M.path x i (len n)) = _
  rw [M.path_eq _ _ le_rfl]
  rfl

#print axioms program
#print axioms result
end Complete
end
end Slack.Jump
