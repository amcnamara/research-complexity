import Std

namespace TwoReads

def steps {C : Type} (rot : C → C) : Nat → C → C
  | 0, c => c
  | k+1, c => steps rot k (rot c)

structure Cells (C I : Type) where
  row : C → I
  col : C → I
  diag : I → C
  tr : C → C
  rot : C → C
  prev : C → C
  transpose : ∀ c, tr (tr c) = c
  swap : ∀ c, row (tr c) = col c
  diagRow : ∀ i, row (diag i) = i
  diagCol : ∀ i, col (diag i) = i
  back : ∀ c, prev (rot c) = c
  next : ∀ c, rot (prev c) = c
  stays : ∀ c, row (rot c) = row c
  orbit : ∀ c, ∃ k, steps rot k c = diag (row c)
  connected : ∀ x : I → Bool, (∀ c, x (row c) = x (col c)) → ∀ i j, x i = x j

namespace Cells
variable {C I : Type} (d : Cells C I)

def rows (x : I → Bool) (c : C) := x (d.row c)
def cols (x : I → Bool) (c : C) := x (d.col c)
def f (z : C → Bool) (c : C) := z (d.tr c)
def g (z : C → Bool) (c : C) := z (d.tr (d.rot c))

theorem once (t : C) :
    (∃ c, d.tr c = t ∧ ∀ b, d.tr b = t → b = c) ∧
    (∃ c, d.tr (d.rot c) = t ∧ ∀ b, d.tr (d.rot b) = t → b = c) := by
  constructor
  · exact ⟨d.tr t, d.transpose _, fun b h => by rw [← h, d.transpose]⟩
  · exact ⟨d.prev (d.tr t), by rw [d.next, d.transpose],
       fun b h => by rw [← h, d.transpose, d.back]⟩

theorem pairs (x : I → Bool) :
    d.f (d.rows x) = d.cols x ∧ d.g (d.cols x) = d.rows x := by
  constructor
  · funext c
    simp only [f, rows, cols, d.swap]
  · funext c
    simp only [g, rows, cols, ← d.swap, d.transpose, d.stays]

theorem tails (z : C → Bool) :
    d.g (d.f z) = z ↔ ∃ x, z = d.rows x := by
  constructor
  · intro h
    have fixed : ∀ c, z (d.rot c) = z c := by
      intro c
      simpa only [f, g, d.transpose] using congrFun h c
    have all : ∀ k c, z (steps d.rot k c) = z c := by
      intro k
      induction k with
      | zero => intro c; rfl
      | succ k ih => intro c; rw [steps, ih, fixed]
    refine ⟨fun i => z (d.diag i), ?_⟩
    funext c
    obtain ⟨k,hk⟩ := d.orbit c
    exact (show z (d.diag (d.row c)) = z c by rw [← hk, all]).symm
  · rintro ⟨x,rfl⟩
    rw [(d.pairs x).1, (d.pairs x).2]

theorem heads (z : C → Bool) :
    d.f (d.g z) = z ↔ ∃ x, z = d.cols x := by
  constructor
  · intro h
    obtain ⟨x,hx⟩ := (d.tails (d.g z)).mp (by rw [h])
    exact ⟨x, by rw [← h, hx, (d.pairs x).1]⟩
  · rintro ⟨x,rfl⟩
    rw [(d.pairs x).2, (d.pairs x).1]

theorem common (z : C → Bool) (ht : d.g (d.f z) = z) (hh : d.f (d.g z) = z) :
    ∀ i j, z i = z j := by
  obtain ⟨x,hx⟩ := (d.tails z).mp ht
  obtain ⟨y,hy⟩ := (d.heads z).mp hh
  have eq : x = y := by
    funext i
    simpa only [rows, cols, d.diagRow, d.diagCol] using
      congrFun (hx.symm.trans hy) (d.diag i)
  subst y
  have agree : ∀ c, x (d.row c) = x (d.col c) := fun c => congrFun (hx.symm.trans hy) c
  intro i j
  rw [hx]
  exact d.connected x agree _ _

#print axioms once
#print axioms pairs
#print axioms tails
#print axioms heads
#print axioms common
end Cells
end TwoReads
