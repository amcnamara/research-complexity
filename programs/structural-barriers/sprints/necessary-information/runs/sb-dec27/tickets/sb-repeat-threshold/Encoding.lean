import Upper
import Program

/-! Relate the upper and lower bounds in one model. Here an admissible
program has a single finite gate type. All assignments are quantified
before forming any records. -/
namespace Threshold
open scoped Classical
noncomputable section

structure Admissible {G : Type} (n k : ℕ) (P : Graph G) : Prop where
  legal : P.legal n (2^n)
  bound : ∀ y, (P.execute y).addr.length ≤ 2*n+k
  cover : ∀ y, ∀ j < n, ∀ a, (j,a) ∈ (P.execute y).addr
  cells : ∀ y, (P.execute y).cells.Perm (List.range (2^n))
  exact : ∀ y, (P.execute y).out = true ↔
    (∀ j < n, y.bit j false = y.bit j true) ∧ y.table (y.index 0 n) = true

namespace Encoding

lemma represent (s d j : ℕ) (hj : j < 2^d) :
    ∃ f : ℕ → Bool, ∀ y : Input,
      (∀ u, s ≤ u → u < s+d → y.bit u true = f u) → y.index s d = j := by
  induction d generalizing s j with
  | zero =>
    rw [pow_zero] at hj
    exact ⟨fun _ => false,fun _ _ => by rw [Input.index]; omega⟩
  | succ d ih =>
    rw [pow_succ] at hj
    let b := decide (2^d ≤ j)
    have small : j - gain b d < 2^d := by
      by_cases h : 2^d ≤ j
      · simp [gain,b,h]; omega
      simp [gain,b,h]; omega
    have fits : gain b d ≤ j := by
      by_cases h : 2^d ≤ j <;> simp [gain,b,h]
    obtain ⟨f,ok⟩ := ih (s+1) _ small
    refine ⟨fun u => if u = s then b else f u,?_⟩
    intro y a
    have top := a s le_rfl (by omega)
    simp only [if_true] at top
    rw [Input.index,top,ok y,Nat.add_sub_of_le fits]
    intro u lo hi
    simpa [show u ≠ s by omega] using a u (by omega) (by omega)

abbrev A (n : ℕ) := Fin n × Bool
abbrev I (n : ℕ) := Fin (2^n)
abbrev W (n : ℕ) := A n ⊕ I n
abbrev Env (n : ℕ) := W n → Bool
abbrev R (n : ℕ) := Revisit.Tree (W n) Bool

variable {n : ℕ}

def pick {m : ℕ} (pos : 0 < m) (j : ℕ) : Fin m := ⟨j % m,Nat.mod_lt _ pos⟩

lemma pick_val {m : ℕ} (pos : 0 < m) (j : Fin m) : pick pos j.val = j :=
  Fin.ext (Nat.mod_eq_of_lt j.isLt)

def extend (hn : 0 < n) (a : Env n) : Input where
  bit j b := a (.inl (pick hn j,b))
  table j := a (.inr (pick (Nat.two_pow_pos n) j))

def equal (i : I n) (a : A n) :=
  (represent 0 n i.val i.isLt).choose a.1.val

lemma diagonal (hn : 0 < n) (i : I n) (v : I n → Bool) :
    let y := extend hn (Revisit.diag equal i v)
    (∀ j < n, y.bit j false = y.bit j true) ∧ y.index 0 n = i.val := by
  refine ⟨fun _ _ => rfl,(represent 0 n i.val i.isLt).choose_spec _ ?_⟩
  intro u _ hi
  change (represent 0 n i.val i.isLt).choose (u % n) = _
  rw [Nat.mod_eq_of_lt (by omega : u < n)]

def code (hn : 0 < n) : Tree → R n
  | .done b => .leaf b
  | .ask (.addr j b) f => .ask (.inl (pick hn j,b)) fun z => code hn (f z)
  | .ask (.cell j) f => .ask (.inr (pick (Nat.two_pow_pos n) j)) fun z => code hn (f z)

variable (hn : 0 < n) (t : Tree) (a : Env n)

lemma result : (code hn t).result a = (t.run (extend hn a)).out := by
  induction t with
  | done => rfl
  | ask w f ih => cases w <;> rw [code,Revisit.Tree.result,ih] <;> rfl

lemma trace :
    let z := t.run (extend hn a)
    let l := (code hn t).wires a
    l.length = z.addr.length + z.cells.length ∧
      Revisit.cells l = z.cells.map (pick (Nat.two_pow_pos n)) ∧
      ∀ j ∈ z.addr, Sum.inl (pick hn j.1,j.2) ∈ l := by
  induction t with
  | done => simp [code,Revisit.Tree.wires,Tree.run,Revisit.cells]
  | ask w f ih =>
    cases w with
    | addr j b =>
      obtain ⟨len,cs,add⟩ := ih (a (.inl (pick hn j,b)))
      simp only [code,Revisit.Tree.wires,Revisit.cells,Tree.run,before,List.nil_append,
        List.cons_append,List.length_cons,len,cs]
      refine ⟨?_,rfl,?_⟩
      · rw [Nat.succ_add]
        rfl
      intro z h
      rcases List.mem_cons.mp h with rfl|h'
      · exact List.mem_cons_self
      exact List.mem_cons_of_mem _ (add z h')
    | cell j =>
      obtain ⟨len,cs,add⟩ := ih (a (.inr (pick (Nat.two_pow_pos n) j)))
      simp only [code,Revisit.Tree.wires,Revisit.cells,Tree.run,before,List.nil_append,
        List.cons_append,List.length_cons,len,cs,List.map_cons]
      exact ⟨rfl,rfl,fun z hz => List.mem_cons_of_mem _ (add z hz)⟩

end Encoding
end
end Threshold
